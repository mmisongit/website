#!/usr/bin/env python3
"""Build the unroller.app landing pages, guides, sitemap and robots.txt, then check the output.

Run from the repository root:  python3 unroller/build.py
Cloudflare Pages serves unroller.app and maps /, /de/ and /guides/ to these files via /_redirects.
"""
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content import APP_ID, INDEXNOW_KEY, ONE_LINER, PAGES, PRICING_EN, PROVIDER_TOKEN, SITE  # noqa: E402
from compare import COMPARE_INDEX, COMPARISONS  # noqa: E402
from guides import GUIDES, GUIDES_INDEX  # noqa: E402
from guides_i18n import GUIDES_I18N  # noqa: E402

ROOT = Path(__file__).resolve().parent          # unroller/
REPO = ROOT.parent
ASSETS = "/unroller/assets/"
RATINGS = ROOT / "ratings.json"
AUTHOR = {"@type": "Person", "name": "Mohamed Makled"}
e = html.escape
for _g in GUIDES + GUIDES_I18N:
    _g["base"] = "guides"
for _c in COMPARISONS:
    _c["base"] = "compare"
ARTICLES = GUIDES + GUIDES_I18N + COMPARISONS
GUIDE_BY_SLUG = {g["slug"]: g for g in ARTICLES}
COMPARISONS_EN = [c for c in COMPARISONS if c.get("lang", "en") == "en"]  # the /compare/ index is English
ARTICLES_DE = [a for a in ARTICLES if a.get("lang") == "de"]  # linked from the German home page instead
SECTION_NAME = {"guides": "Guides", "compare": "Compare"}


# ---------- shared pieces ----------

def store_ratings():
    """Fresh App Store ratings per country; falls back to the last committed values offline."""
    cached = json.loads(RATINGS.read_text()) if RATINGS.exists() else {}
    fresh = {}
    for page in PAGES.values():
        country = page["store_country"]
        try:
            url = f"https://itunes.apple.com/lookup?id={APP_ID}&country={country}"
            with urllib.request.urlopen(url, timeout=10) as r:
                result = json.load(r)["results"][0]
            fresh[country] = {"rating": round(result["averageUserRating"], 1), "count": result["userRatingCount"]}
        except Exception as error:  # offline or lookup change: keep the committed numbers
            print(f"warning: rating lookup for {country} failed ({error}); using cached value")
            fresh[country] = cached[country]
    RATINGS.write_text(json.dumps(fresh, indent=2) + "\n")
    return fresh


def store_url(campaign):
    if len(campaign) > 40:
        raise ValueError(f"campaign token '{campaign}' is longer than App Store Connect's 40 characters")
    if PROVIDER_TOKEN:
        return f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt={PROVIDER_TOKEN}&ct={campaign}&mt=8"
    return f"https://apps.apple.com/app/id{APP_ID}"


def guide_url(slug=None, base="guides"):
    return f"/{base}/{slug}/" if slug else f"/{base}/"


def article_url(slug):
    """URL of a guide or comparison page by slug."""
    return guide_url(slug, GUIDE_BY_SLUG[slug]["base"])


def md_url(path):
    """Markdown twin of a page: /guides/x/ -> /guides/x/index.md (served by _redirects, canonical via _headers)."""
    return path + "index.md"


def inline(text):
    """Escape text and turn [label](/path/) into links."""
    return re.sub(r"\[([^\]]+)\]\((/[^)\s]*)\)", r'<a href="\2">\1</a>', e(text))


def plain(text):
    return re.sub(r"\[([^\]]+)\]\((/[^)\s]*)\)", r"\1", text)


def badge(alt, link):
    return (f'<a class="store-badge" href="{e(link)}">'
            f'<img src="/assets/app-store-badge.svg" alt="{e(alt)}" width="150" height="50"></a>')


def shot(file, alt, cls="shot", eager=False):
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="{ASSETS}{file}" alt="{e(alt)}" width="601" height="1300" {loading}>'


def number(value, lang):
    if lang != "de":
        return f"{value:,}"
    return f"{value}".replace(".", ",") if isinstance(value, float) else f"{value:,}".replace(",", ".")


def head(lang, og_locale, title, description, path, graph, alternates="", preload=""):
    url = SITE + path
    return f"""<!doctype html>
<html lang="{lang}">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{e(title)}</title>
    <meta name="description" content="{e(description)}">
    <link rel="canonical" href="{url}">
    <link rel="alternate" type="text/markdown" href="{md_url(path)}">
{alternates}    <meta name="apple-itunes-app" content="app-id={APP_ID}">
    <meta name="theme-color" content="#073781">
    <meta property="og:type" content="{'article' if path.count('/') >= 3 else 'website'}">
    <meta property="og:site_name" content="Unroller">
    <meta property="og:locale" content="{og_locale}">
    <meta property="og:title" content="{e(title)}">
    <meta property="og:description" content="{e(description)}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{SITE}{ASSETS}og.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" type="image/png" href="/Favicon/unroller-app-icon.png">
    <link rel="apple-touch-icon" href="{ASSETS}unroller-icon.jpg">
{preload}    <link rel="stylesheet" href="/unroller/landing.css">
    <script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)}
    </script>
</head>
"""


def topbar(home, links):
    items = "\n".join(f'                <a href="{href}"{extra}>{e(label)}</a>' for label, href, extra in links)
    return f"""        <nav class="topbar wrap" aria-label="Main navigation">
            <a class="brand" href="{home}"><img src="/Favicon/unroller-app-icon.png" alt="" width="32" height="32"><span>Unroller</span></a>
            <div class="topbar-links">
{items}
            </div>
        </nav>"""


def footer(foot, links_extra=""):
    return f"""    <footer class="site-footer">
        <div class="wrap">
            <nav aria-label="Footer navigation">
                <a href="{SITE}/support">{e(foot['support'])}</a>
                <a href="{SITE}/privacy">{e(foot['privacy'])}</a>
                <a href="{SITE}/terms">{e(foot['terms'])}</a>
                <a href="https://mmcapitals.com/">{e(foot['all'])}</a>
{links_extra}            </nav>
            <p>© 2026 Mohamed Makled · <a href="mailto:support@mmcapitals.com">support@mmcapitals.com</a></p>
        </div>
    </footer>
</body>
</html>
"""


def faq_html(items, with_links=False):
    out = []
    for item in items:
        q, a = item[0], item[1]
        more = ""
        if with_links and len(item) > 2:
            more = f' <a href="{guide_url(item[2])}">Read the full guide</a>'
        out.append(f'            <details>\n                <summary>{e(q)}</summary>\n'
                   f'                <p>{inline(a)}{more}</p>\n            </details>')
    return "\n".join(out)


def faq_schema(url, items):
    return {"@type": "FAQPage", "@id": url + "#faq",
            "mainEntity": [{"@type": "Question", "name": i[0],
                            "acceptedAnswer": {"@type": "Answer", "text": plain(i[1])}} for i in items]}


# ---------- landing pages ----------

def render_landing(lang, page, rating):
    url = SITE + page["path"]
    link = store_url(page["campaign"])
    nav, sw = page["nav"], page["switch"]
    rating_text = page["rating"].format(rating=number(rating["rating"], lang), count=number(rating["count"], lang))
    alternates = "".join(
        f'    <link rel="alternate" hreflang="{p["html_lang"]}" href="{SITE}{p["path"]}">\n' for p in PAGES.values())
    alternates += f'    <link rel="alternate" hreflang="x-default" href="{SITE}/">\n'
    hero_a, hero_b = page["hero_images"]
    graph = [
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Unroller", "inLanguage": lang},
        {
            "@type": "SoftwareApplication", "@id": SITE + "/#app", "name": "Unroller",
            "description": page["description"], "url": url, "operatingSystem": "iOS 17.0 or later",
            "applicationCategory": "UtilitiesApplication", "installUrl": f"https://apps.apple.com/app/id{APP_ID}",
            "image": SITE + ASSETS + "unroller-icon.jpg",
            "screenshot": [SITE + ASSETS + f for f, _ in page["hero_images"]],
            "inLanguage": lang, "author": AUTHOR,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD" if lang == "en" else "EUR"},
            "aggregateRating": {"@type": "AggregateRating", "ratingValue": rating["rating"],
                                "ratingCount": rating["count"], "bestRating": 5, "worstRating": 1},
        },
        faq_schema(url, page["faq"]),
    ]
    links = [(nav["how"], "#how", ""), (nav["features"], "#features", "")]
    if lang == "en":
        links.append(("Guides", guide_url(), ""))
    links += [(nav["faq"], "#faq", ""), (sw["label"], sw["path"], f' hreflang="{sw["lang"]}" lang="{sw["lang"]}"')]
    steps = "\n".join(f"                <li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in page["how"]["steps"])
    features = "\n".join(f"                <li><h3>{e(t)}</h3><p>{inline(d)}</p></li>" for t, d in page["features"]["items"])
    feature_shots = "\n".join(f"                {shot(f, a)}" for f, a in page["features"]["images"])
    extra_foot = (f'                <a href="{guide_url()}">Guides</a>\n'
                  f'                <a href="{guide_url(base="compare")}">Compare apps</a>\n') if lang == "en" else "".join(
        f'                <a href="{article_url(a["slug"])}">{e(a["footer_label"])}</a>\n' for a in ARTICLES_DE)
    extra_foot += f'                <a href="{sw["path"]}" hreflang="{sw["lang"]}" lang="{sw["lang"]}">{e(sw["label"])}</a>\n'

    return head(page["html_lang"], page["og_locale"], page["title"], page["description"], page["path"], graph,
                alternates, f'    <link rel="preload" as="image" href="{ASSETS}{hero_a[0]}">\n') + f"""<body>
    <a class="skip-link" href="#main-content">{e(page['skip'])}</a>
    <header class="hero">
{topbar(page['path'], links)}
        <div class="hero-body wrap">
            <div class="hero-copy">
                <h1>{e(page['h1'])}</h1>
                <p class="lead">{e(page['lead'])}</p>
                {badge(page['badge_alt'], link)}
                <p class="note">{e(page['note'])}</p>
                <p class="rating"><span aria-hidden="true">★★★★★</span> {e(rating_text)}</p>
            </div>
            <div class="hero-shots">
                {shot(*hero_a, cls="shot shot-front", eager=True)}
                {shot(*hero_b, cls="shot shot-back", eager=True)}
            </div>
        </div>
    </header>
    <main id="main-content">
        <section class="section wrap split" id="how" aria-labelledby="how-title">
            <div>
                <h2 id="how-title">{e(page['how']['h2'])}</h2>
                <ol class="steps">
{steps}
                </ol>
            </div>
            {shot(*page['how']['image'])}
        </section>
        <section class="section band" id="features" aria-labelledby="features-title">
            <div class="wrap">
                <h2 id="features-title">{e(page['features']['h2'])}</h2>
                <ul class="features">
{features}
                </ul>
                <div class="shot-row">
{feature_shots}
                </div>
            </div>
        </section>
        <section class="section wrap two-col" aria-label="{e(page['privacy']['h2'])}">
            <div>
                <h2>{e(page['privacy']['h2'])}</h2>
                <p>{e(page['privacy']['text'])} <a href="{SITE}/privacy">{e(page['privacy']['link'])}</a></p>
            </div>
            <div>
                <h2>{e(page['pricing']['h2'])}</h2>
                <p>{inline(page['pricing']['text'])}</p>
            </div>
        </section>
        <section class="section wrap faq" id="faq" aria-labelledby="faq-title">
            <h2 id="faq-title">{e(page['faq_h2'])}</h2>
{faq_html(page['faq'], with_links=True)}
        </section>
        <section class="cta" aria-labelledby="cta-title">
            <div class="wrap">
                <h2 id="cta-title">{e(page['cta']['h2'])}</h2>
                <p>{e(page['cta']['text'])}</p>
                {badge(page['badge_alt'], link)}
            </div>
        </section>
    </main>
""" + footer(page["footer"], extra_foot)


# ---------- guides ----------

EN = PAGES["en"]
DE = PAGES["de"]
GUIDE_NAV = [("Guides", guide_url(), ""), ("Compare", guide_url(base="compare"), ""), ("FAQ", "/#faq", ""),
             ("Download", store_url("web-guides"), "")]

# Article pages are English unless the article sets "lang". Other languages have no section index of their own.
# German articles link back to /de/; Japanese has no home page, so its articles link to the English one.
# Translations of one page share a "group" and point to each other via hreflang.
UI = {
    "en": {
        "page": EN, "og": "en_US", "home": "/", "nav": GUIDE_NAV,
        "byline": "By Mohamed Makled, developer of Unroller · Updated", "questions": "Questions", "related": "Related",
        "months": ["January", "February", "March", "April", "May", "June", "July", "August", "September",
                   "October", "November", "December"], "date": "{d} {m} {y}",
        "pitch": "shows your photos one at a time. Swipe left to delete, right to keep, and work through your "
                 "library month by month. Swiping and your first 15 deletions are free; after that, deleting needs "
                 "Unroller Pro.",
        "md_by": "By Mohamed Makled, developer of Unroller. Updated {date}.", "md_store": "Download on the App Store",
    },
    "de": {
        "page": DE, "og": "de_DE", "home": "/de/",
        "nav": [("So geht’s", "/de/#how", ""), ("FAQ", "/de/#faq", ""), ("Laden", store_url("web-guides-de"), "")],
        "byline": "Von Mohamed Makled, Entwickler von Unroller · Aktualisiert am", "questions": "Fragen",
        "related": "Weitere Seiten",
        "months": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober",
                   "November", "Dezember"], "date": "{d}. {m} {y}",
        "pitch": "zeigt dir deine Fotos einzeln. Nach links wischen zum Löschen, nach rechts zum Behalten, Monat für "
                 "Monat durch deine Mediathek. Wischen und die ersten 15 Löschungen sind kostenlos; danach brauchst "
                 "du zum Löschen Unroller Pro.",
        "md_by": "Von Mohamed Makled, Entwickler von Unroller. Aktualisiert am {date}.",
        "md_store": "Im App Store laden",
    },
    "ja": {
        "page": {"skip": "本文へスキップ", "badge_alt": "App Storeからダウンロード",
                 "footer": {"support": "サポート（英語）", "privacy": "プライバシー（英語）", "terms": "利用規約（英語）",
                            "all": "すべてのアプリ（英語）"}},
        "og": "ja_JP", "home": "/", "nav": [("ダウンロード", store_url("web-guides-ja"), "")],
        "byline": "Mohamed Makled（Unroller開発者）· 更新日：", "questions": "よくある質問", "related": "関連ページ",
        "months": [str(n) for n in range(1, 13)], "date": "{y}年{m}月{d}日",
        "pitch": "は、写真を1枚ずつ表示して整理するアプリです。左にスワイプで削除、右にスワイプで保存。ライブラリを1か月ずつ"
                 "片づけられます。スワイプでの整理と最初の15件の削除は無料で、それ以降の削除にはUnroller Proが必要です。",
        "md_by": "Mohamed Makled（Unroller開発者）。更新日：{date}", "md_store": "App Storeからダウンロード",
    },
}
LANGUAGE_NAME = {"en": "English", "de": "Deutsch", "ja": "日本語"}


def lang_of(article):
    return article.get("lang", "en")


def translations(article):
    """All language versions of a page as {lang: article}, itself included; empty when there is only one."""
    group = article.get("group")
    versions = {lang_of(a): a for a in ARTICLES if group and a.get("group") == group}
    return versions if len(versions) > 1 else {}


def callout(campaign, lang="en"):
    ui = UI[lang]
    return f"""                <aside class="callout" aria-label="Unroller">
                    <img class="callout-icon" src="{ASSETS}unroller-icon.jpg" alt="" width="64" height="64" loading="lazy">
                    <div>
                        <p><strong>Unroller</strong> {ui['pitch']}</p>
                        {badge(ui['page']['badge_alt'], store_url(campaign))}
                    </div>
                </aside>"""


def table_html(table):
    head = "".join(f'<th scope="col">{e(h)}</th>' for h in table["head"])
    rows = "\n".join("                        <tr>" + f'<th scope="row">{e(r[0])}</th>'
                     + "".join(f"<td>{e(c)}</td>" for c in r[1:]) + "</tr>" for r in table["rows"])
    return (f'                <div class="table-wrap">\n                    <table class="compare-table">\n'
            f'                        <caption>{e(table["caption"])}</caption>\n'
            f'                        <thead><tr>{head}</tr></thead>\n                        <tbody>\n{rows}\n'
            f'                        </tbody>\n                    </table>\n                </div>')


def render_guide(guide):
    lang = lang_of(guide)
    ui = UI[lang]
    base = guide["base"]
    path = guide_url(guide["slug"], base)
    url = SITE + path
    section_url, section_name = guide_url(base=base), SECTION_NAME[base]
    alternates, nav = "", ui["nav"]
    versions = translations(guide)
    if versions:
        alternates = "".join(f'    <link rel="alternate" hreflang="{code}" href="{SITE}{article_url(a["slug"])}">\n'
                             for code, a in sorted(versions.items()))
        alternates += f'    <link rel="alternate" hreflang="x-default" href="{SITE}{article_url(versions["en"]["slug"])}">\n'
        nav = nav + [(LANGUAGE_NAME[code], article_url(a["slug"]), f' hreflang="{code}" lang="{code}"')
                     for code, a in sorted(versions.items()) if code != lang]
    campaign = (("guide-" if base == "guides" else "vs-") + guide["slug"])[:40]
    body = []
    for section in guide["sections"]:
        parts = [f'            <section>\n                <h2>{e(section["h2"])}</h2>']
        parts += [f"                <p>{inline(p)}</p>" for p in section.get("paras", [])]
        if section.get("steps"):
            items = "\n".join(f"                    <li>{inline(s)}</li>" for s in section["steps"])
            parts.append(f'                <ol class="howto">\n{items}\n                </ol>')
        if section.get("table"):
            parts.append(table_html(section["table"]))
        if section.get("figure"):
            file, alt, caption = section["figure"]
            parts.append(f'                <figure>\n                    {shot(file, alt)}\n'
                         f'                    <figcaption>{e(caption)}</figcaption>\n                </figure>')
        parts += [f"                <p>{inline(p)}</p>" for p in section.get("after", [])]
        if section.get("cta"):
            parts.append(callout(campaign, lang))
        parts.append("            </section>")
        body.append("\n".join(parts))
    related = "\n".join(
        f'                <li><a href="{article_url(s)}">{e(GUIDE_BY_SLUG[s]["h1"])}</a></li>' for s in guide["related"])
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Unroller", "item": SITE + ui["home"]}]
    if lang == "en":
        crumbs.append({"@type": "ListItem", "position": 2, "name": section_name, "item": SITE + section_url})
        crumb_html = f'<a href="/">Unroller</a> › <a href="{section_url}">{section_name}</a>'
    else:
        crumb_html = f'<a href="{ui["home"]}">Unroller</a>'
    crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": guide["h1"], "item": url})
    graph = [
        {"@type": "Article", "@id": url + "#article", "headline": guide["h1"], "description": guide["description"],
         "image": SITE + ASSETS + "og.jpg", "datePublished": guide["published"],
         "dateModified": guide.get("modified", guide["published"]), "author": AUTHOR, "publisher": AUTHOR,
         "mainEntityOfPage": url, "inLanguage": lang, "about": {"@id": SITE + "/#app"}},
        {"@type": "BreadcrumbList", "itemListElement": crumbs},
        faq_schema(url, guide["faq"]),
    ]
    date = guide.get("modified", guide["published"])
    pretty = ui["date"].format(d=int(date[8:10]), m=ui["months"][int(date[5:7]) - 1], y=date[:4])
    intro = "\n".join(f'            <p class="article-lead">{inline(p)}</p>' for p in guide["intro"])
    related_html = f"""        <aside class="related" aria-labelledby="related-title">
            <h2 id="related-title">{ui['related']}</h2>
            <ul>
{related}
            </ul>
        </aside>
""" if guide["related"] else ""
    foot_extra = f'                <a href="{guide_url()}">Guides</a>\n' if lang == "en" else ""
    return head(lang, ui["og"], guide["title"], guide["description"], path, graph, alternates) + f"""<body>
    <a class="skip-link" href="#main-content">{e(ui['page']['skip'])}</a>
    <header class="guide-header">
{topbar(ui['home'], nav)}
    </header>
    <main id="main-content" class="wrap article">
        <nav class="breadcrumb" aria-label="Breadcrumb">{crumb_html}</nav>
        <article>
            <h1>{e(guide['h1'])}</h1>
            <p class="byline">{ui['byline']} <time datetime="{date}">{pretty}</time></p>
{intro}
{chr(10).join(body)}
            <section class="faq" id="faq">
                <h2>{ui['questions']}</h2>
{faq_html(guide['faq'])}
            </section>
        </article>
{related_html}    </main>
""" + footer(ui["page"]["footer"], foot_extra)


def render_guides_index(index=GUIDES_INDEX, items=GUIDES, base="guides", campaign="web-guides-index"):
    path = guide_url(base=base)
    url = SITE + path
    cards = "\n".join(
        f'                <li><a href="{guide_url(g["slug"], base)}"><h2>{e(g["h1"])}</h2><p>{e(g["card"])}</p></a></li>'
        for g in items)
    graph = [{"@type": "CollectionPage", "@id": url, "url": url, "name": index["h1"],
              "description": index["description"], "inLanguage": "en",
              "hasPart": [{"@type": "Article", "headline": g["h1"], "url": SITE + guide_url(g["slug"], base)} for g in items]},
             {"@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Unroller", "item": SITE + "/"},
                 {"@type": "ListItem", "position": 2, "name": SECTION_NAME[base], "item": url}]}]
    return head("en", "en_US", index["title"], index["description"], path, graph) + f"""<body>
    <a class="skip-link" href="#main-content">Skip to content</a>
    <header class="guide-header">
{topbar('/', GUIDE_NAV)}
    </header>
    <main id="main-content" class="wrap article">
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Unroller</a> › {SECTION_NAME[base]}</nav>
        <h1>{e(index['h1'])}</h1>
        <p class="article-lead">{e(index['intro'])}</p>
        <ul class="guide-cards">
{cards}
        </ul>
{callout(campaign)}
    </main>
""" + footer(EN["footer"])


# ---------- markdown twins and llms.txt (for AI crawlers and answer engines) ----------

def md_links(text):
    """Make [label](/path/) links absolute, so they still work when the markdown is read on its own."""
    return re.sub(r"\]\((/[^)\s]*)\)", lambda m: f"]({SITE}{m.group(1)})", text)


def md_faq(items):
    return [line for q, a, *_ in items for line in (f"### {q}", "", md_links(a), "")]


def render_landing_md(lang, page):
    link = store_url(page["campaign"] + "-md")
    out = [f"# {page['h1']}", "", f"> {page['description']}", "", page["lead"], "", page["note"], "",
           f"[{page['badge_alt']}]({link})", "", f"## {page['how']['h2']}", ""]
    out += [f"{i}. **{t}**: {d}" for i, (t, d) in enumerate(page["how"]["steps"], 1)]
    out += ["", f"## {page['features']['h2']}", ""]
    out += [f"- **{t}**: {md_links(d)}" for t, d in page["features"]["items"]]
    out += ["", f"## {page['privacy']['h2']}", "", f"{page['privacy']['text']} [{page['privacy']['link']}]({SITE}/privacy)",
            "", f"## {page['pricing']['h2']}", "", md_links(page["pricing"]["text"]), "", f"## {page['faq_h2']}", ""]
    out += md_faq(page["faq"])
    if lang == "en":
        out += ["## Guides", ""] + [f"- [{g['h1']}]({SITE}{guide_url(g['slug'])})" for g in GUIDES] + [""]
    elif ARTICLES_DE:
        out += ["## Ratgeber", ""] + [f"- [{a['h1']}]({SITE}{article_url(a['slug'])})" for a in ARTICLES_DE] + [""]
    return "\n".join(out)


def render_guide_md(guide):
    ui = UI[lang_of(guide)]
    date = guide.get("modified", guide["published"])
    out = [f"# {guide['h1']}", "", ui["md_by"].format(date=date), ""]
    out += [md_links(p) + "\n" for p in guide["intro"]]
    for section in guide["sections"]:
        out += [f"## {section['h2']}", ""]
        out += [md_links(p) + "\n" for p in section.get("paras", [])]
        if section.get("steps"):
            out += [f"{i}. {md_links(t)}" for i, t in enumerate(section["steps"], 1)] + [""]
        if section.get("table"):
            t = section["table"]
            out += ["| " + " | ".join(t["head"]) + " |", "|" + "---|" * len(t["head"])]
            out += ["| " + " | ".join(row) + " |" for row in t["rows"]] + ["", f"*{t['caption']}*", ""]
        if section.get("figure"):
            file, alt, caption = section["figure"]
            out += [f"![{alt}]({SITE}{ASSETS}{file})", "", f"*{caption}*", ""]
        out += [md_links(p) + "\n" for p in section.get("after", [])]
        if section.get("cta"):
            out += [f"**Unroller** {ui['pitch']} "
                    f"[{ui['md_store']}]({store_url(('md-' + guide['slug'])[:40])})", ""]
    out += [f"## {ui['questions']}", ""] + md_faq(guide["faq"])
    if guide["related"]:
        out += [f"## {ui['related']}", ""]
        out += [f"- [{GUIDE_BY_SLUG[s]['h1']}]({SITE}{article_url(s)})" for s in guide["related"]]
    return "\n".join(out) + "\n"


def render_guides_index_md(index=GUIDES_INDEX, items=GUIDES, base="guides"):
    out = [f"# {index['h1']}", "", index["intro"], ""]
    out += [f"- [{g['h1']}]({SITE}{guide_url(g['slug'], base)}): {g['card']}" for g in items]
    return "\n".join(out) + "\n"


def render_llms_txt():
    """llms.txt (llmstxt.org): what Unroller is, who it is for, and the pages worth reading, as markdown links."""
    out = ["# Unroller", "", f"> {ONE_LINER}", "",
           "Unroller shows photos and videos one at a time. Swipe left to mark for deletion, right to keep, and "
           "confirm the marked items in one go. They go to Recently Deleted in the Photos app, where they can be "
           "restored for 30 days. Works on iOS 17 or later. Photos are sorted on the device and never uploaded.", "",
           "- Made for: iPhone users with a large, messy camera roll who want to decide photo by photo, in short "
           "sessions, and see how much storage they free.",
           "- Also included: month-by-month progress, categories (Screenshots, Live Photos, largest files first, "
           "not in any album), a duplicate and similar-photo finder, a video compressor, an album cleaner, "
           "a photo-to-PDF converter and a hidden folder.",
           "- Not for: people who want photos deleted automatically without looking at them, Android users, or "
           "anyone looking for a cloud backup.",
           f"- Pricing: {PRICING_EN}", "",
           "## Pages", "",
           f"- [Unroller home]({SITE}/index.md): what the app does, features, privacy, pricing and FAQ",
           f"- [Unroller auf Deutsch]({SITE}/de/index.md): the German home page",
           f"- [Guides]({SITE}/guides/index.md): step-by-step guides for cleaning up iPhone photos", "",
           f"- [Comparisons]({SITE}/compare/index.md): Unroller compared with other photo cleaner apps", "",
           "## Guides", ""]
    out += [f"- [{g['h1']}]({SITE}{md_url(guide_url(g['slug']))}): {g['card']}" for g in GUIDES]
    out += [f"- [{g['h1']}]({SITE}{md_url(guide_url(g['slug']))}): {g['card']}" for g in GUIDES_I18N]
    out += ["", "## Comparisons", ""]
    out += [f"- [{c['h1']}]({SITE}{md_url(guide_url(c['slug'], 'compare'))}): {c['card']}" for c in COMPARISONS]
    out += ["", "## Optional", "",
            f"- [Unroller on the App Store]({store_url('web-llms')}): download, ratings, screenshots",
            f"- [Privacy policy]({SITE}/privacy)", f"- [Support]({SITE}/support)", f"- [Terms]({SITE}/terms)", ""]
    return "\n".join(out)


def write_headers():
    """Write /_headers (Cloudflare Pages only): markdown twins point at their HTML page as canonical."""
    lines = ["# Generated by unroller/build.py. Cloudflare Pages (unroller.app) only; GitHub Pages ignores it.", ""]
    pairs = [("/index.md", "/"), ("/de/index.md", "/de/"), ("/guides/index.md", "/guides/"),
             ("/guides/:slug/index.md", "/guides/:slug/"), ("/compare/index.md", "/compare/"),
             ("/compare/:slug/index.md", "/compare/:slug/")]
    for src, canonical in pairs:
        lines += [src, "  Content-Type: text/markdown; charset=utf-8",
                  f'  Link: <{SITE}{canonical}>; rel="canonical"', ""]
    lines += ["/llms.txt", "  Content-Type: text/plain; charset=utf-8", ""]
    (REPO / "_headers").write_text("\n".join(lines))
    print("wrote _headers")


# ---------- output and checks ----------

def outputs():
    """(file, page config for checks) for every generated HTML page."""
    files = [(ROOT / p["path"].lstrip("/") / "index.html", {"title": p["title"], "description": p["description"]})
             for p in PAGES.values()]
    files.append((ROOT / "guides" / "index.html", GUIDES_INDEX))
    files.append((ROOT / "compare" / "index.html", COMPARE_INDEX))
    files += [(ROOT / g["base"] / g["slug"] / "index.html", g) for g in ARTICLES]
    return files


def write_meta_files():
    paths = [p["path"] for p in PAGES.values()] + [guide_url()] + [guide_url(g["slug"]) for g in GUIDES + GUIDES_I18N]
    paths += [guide_url(base="compare")] + [guide_url(c["slug"], "compare") for c in COMPARISONS]
    paths += ["/support", "/privacy", "/terms"]
    urls = "\n".join(f"  <url><loc>{SITE}{p}</loc></url>" for p in paths)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


# Top-level folders that belong to unroller.app (or that its pages load). Every other folder in the repo is
# another app's page on mmcapitals.com and gets a 301 there, so unroller.app only ranks for Unroller.
UNROLLER_FOLDERS = {"unroller", "Favicon", "assets"}


def write_redirects():
    """Write /_redirects (read only by Cloudflare Pages, i.e. unroller.app; GitHub Pages ignores it)."""
    others = sorted(p.name for p in REPO.iterdir()
                    if p.is_dir() and not p.name.startswith(".") and p.name not in UNROLLER_FOLDERS)
    rewrites = [("/", "/unroller/"), ("/de/", "/unroller/de/"), ("/guides/", "/unroller/guides/"),
                ("/guides/:slug/", "/unroller/guides/:slug/"), ("/compare/", "/unroller/compare/"),
                ("/compare/:slug/", "/unroller/compare/:slug/")]
    lines = ["# Generated by unroller/build.py. Cloudflare Pages (unroller.app) only; GitHub Pages ignores it.",
             "# First matching rule wins. Only the trailing-slash URLs are served, so Google sees one URL per page.", ""]
    lines += [f"{'/de':<18}{'/de/':<26}301", f"{'/guides':<18}{'/guides/':<26}301",
              f"{'/compare':<18}{'/compare/':<26}301"]
    lines += [f"{src:<18}{dst:<26}200" for src, dst in rewrites]
    # Before /guides/:slug, which would otherwise treat index.md as a slug and add a trailing slash.
    lines.append(f"{'/guides/index.md':<18}{'/unroller/guides/index.md':<26}200")
    lines.append(f"{'/compare/index.md':<18} {'/unroller/compare/index.md'}  200")
    lines += [f"{'/guides/:slug':<18}{'/guides/:slug/':<26}301",
              f"{'/compare/:slug':<18}{'/compare/:slug/':<26}301",
              f"{'/robots.txt':<18}{'/unroller/robots.txt':<26}200",
              f"{'/sitemap.xml':<18}{'/unroller/sitemap.xml':<26}200",
              f"{'/llms.txt':<18}{'/unroller/llms.txt':<26}200",
              f"/{INDEXNOW_KEY}.txt  /unroller/{INDEXNOW_KEY}.txt  200",
              f"{'/index.md':<18}{'/unroller/index.md':<26}200",
              f"{'/de/index.md':<18}{'/unroller/de/index.md':<26}200",
              f"{'/guides/*':<18}{'/unroller/guides/:splat':<26}200",
              f"{'/compare/*':<18}{'/unroller/compare/:splat':<26}200", "",
              "# Other apps live on mmcapitals.com, not on unroller.app."]
    for name in others:
        lines.append(f"/{name}  https://mmcapitals.com/{name}/  301")
        lines.append(f"/{name}/*  https://mmcapitals.com/{name}/:splat  301")
    lines.append("/portfolio.css  https://mmcapitals.com/portfolio.css  301")
    bad = [line for line in lines if line and not line.startswith("#") and len(line.split()) != 3]
    if bad:  # a path as wide as its column runs into the next field and Cloudflare misreads the rule
        sys.exit("malformed _redirects rules:\n" + "\n".join(bad))
    (REPO / "_redirects").write_text("\n".join(lines) + "\n")
    print(f"wrote _redirects ({len(others)} other app folders)")


def local_file(ref):
    """Map a site-absolute URL to the file Cloudflare serves for it."""
    ref = ref.split("?")[0]
    if ref in ("/", "/de/"):
        return ROOT / ref.lstrip("/") / "index.html"
    if ref in ("/index.md", "/de/index.md", "/llms.txt"):
        return ROOT / ref.lstrip("/")
    if ref.startswith(("/guides/", "/compare/")):
        return ROOT / ref.lstrip("/") if ref.endswith(".md") else ROOT / ref.lstrip("/") / "index.html"
    return REPO / ref.lstrip("/")


def check():
    """Fail the build on the mistakes that cost rankings: H1s, schema, FAQ drift, dead local links, lengths."""
    problems = []
    for file, meta in outputs():
        doc = file.read_text()
        name = file.relative_to(REPO)
        if len(re.findall(r"<h1[ >]", doc)) != 1:
            problems.append(f"{name}: needs exactly one h1")
        if len(meta["title"]) > 60:
            problems.append(f"{name}: title is {len(meta['title'])} chars (max 60)")
        if len(meta["description"]) > 155:
            problems.append(f"{name}: description is {len(meta['description'])} chars (max 155)")
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S)
        try:
            graph = json.loads(blocks[0])["@graph"]
            faq_names = [q["name"] for n in graph if n["@type"] == "FAQPage" for q in n["mainEntity"]]
            visible = [html.unescape(s) for s in re.findall(r"<summary>(.*?)</summary>", doc)]
            if faq_names != visible:
                problems.append(f"{name}: FAQ schema and visible FAQ differ")
        except (ValueError, IndexError, KeyError) as error:
            problems.append(f"{name}: JSON-LD invalid ({error})")
        for ref in re.findall(r'(?:src|href)="(/[^"#]*)"', doc):
            if not local_file(ref).exists():
                problems.append(f"{name}: broken local link {ref}")
        for word in ("—", "seamless", "effortless", "delve", "leverage", "robust", "game-chang", "crucial",
                     "elevate", "streamline", "it's not just"):
            if word in doc.lower():
                problems.append(f"{name}: contains '{word}'")
    for g in ARTICLES:
        words = sum(len(plain(t).split()) for s in g["sections"]
                    for t in s.get("paras", []) + s.get("steps", []) + s.get("after", []))
        words += sum(len(p.split()) for p in g["intro"])
        if lang_of(g) == "ja":  # no spaces between words; about two characters count as one word
            words = sum(len(plain(t)) for s in g["sections"]
                        for t in s.get("paras", []) + s.get("steps", []) + s.get("after", [])) // 2
        if not 450 <= words <= 1200:
            problems.append(f"guide {g['slug']}: {words} words (aim for 450-1200)")
        if g.get("group") and "en" not in translations(g):
            problems.append(f"page {g['slug']}: group '{g['group']}' has no English version")
        for slug in g["related"]:
            if slug not in GUIDE_BY_SLUG:
                problems.append(f"page {g['slug']}: unknown related page {slug}")
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print("checks passed")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    print(f"wrote {path.relative_to(REPO)}")


def main():
    ratings = store_ratings()
    for lang, page in PAGES.items():
        write(ROOT / page["path"].lstrip("/") / "index.html", render_landing(lang, page, ratings[page["store_country"]]))
    write(ROOT / "guides" / "index.html", render_guides_index())
    write(ROOT / "compare" / "index.html",
          render_guides_index(COMPARE_INDEX, COMPARISONS_EN, "compare", "web-compare-index"))
    for article in ARTICLES:
        write(ROOT / article["base"] / article["slug"] / "index.html", render_guide(article))
    for lang, page in PAGES.items():
        write(ROOT / page["path"].lstrip("/") / "index.md", render_landing_md(lang, page))
    write(ROOT / "guides" / "index.md", render_guides_index_md())
    write(ROOT / "compare" / "index.md", render_guides_index_md(COMPARE_INDEX, COMPARISONS_EN, "compare"))
    for article in ARTICLES:
        write(ROOT / article["base"] / article["slug"] / "index.md", render_guide_md(article))
    write(ROOT / "llms.txt", render_llms_txt())
    write(ROOT / f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY + "\n")
    write_meta_files()
    write_redirects()
    write_headers()
    check()


if __name__ == "__main__":
    main()
