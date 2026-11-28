#!/usr/bin/env python3
"""Build Stayfile's free web tools on mmcapitals.com and check the output.

Run from the repository root:  python3 stayfile/build.py
Copy lives in stayfile/content.py. The counting logic is stayfile/schengen-calculator/schengen.js,
tested with:  node --test stayfile/tests/
"""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content import (APP_ID, APP_STORE_LIVE, CALCULATOR, PROVIDER_TOKEN, SCHENGEN_COUNTRIES, SITE,  # noqa: E402
                     UPDATED)

ROOT = Path(__file__).resolve().parent          # stayfile/
REPO = ROOT.parent
AUTHOR = {"@type": "Person", "name": "Mohamed Makled"}
LINK = re.compile(r"\[([^\]]+)\]\(((?:/|https://)[^)\s]*)\)")
e = html.escape


def inline(text):
    """Escape text and turn [label](/path/ or https://…) into links."""
    return LINK.sub(r'<a href="\2">\1</a>', e(text, quote=False))


def plain(text):
    return LINK.sub(r"\1", text)


def store_url(campaign):
    if len(campaign) > 40:
        raise ValueError(f"campaign token '{campaign}' is longer than App Store Connect's 40 characters")
    return f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt={PROVIDER_TOKEN}&ct={campaign}&mt=8"


def json_ld(page):
    url = SITE + page["path"]
    graph = [
        {
            "@type": "WebApplication",
            "@id": url + "#app",
            "name": "Schengen 90/180 calculator",
            "url": url,
            "description": page["description"],
            "applicationCategory": "TravelApplication",
            "operatingSystem": "Any",
            "browserRequirements": "Requires JavaScript",
            "isAccessibleForFree": True,
            "inLanguage": "en",
            "dateModified": UPDATED,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "author": AUTHOR,
        },
        {
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
                for q, a in page["faq"]
            ],
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Apps", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Stayfile", "item": SITE + "/stayfile/"},
                {"@type": "ListItem", "position": 3, "name": "Schengen calculator", "item": url},
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def render_section(section):
    parts = [f'<section id="{section["id"]}" aria-labelledby="{section["id"]}-title">',
             f'<h2 id="{section["id"]}-title">{e(section["title"])}</h2>']
    parts += [f"<p>{inline(p)}</p>" for p in section.get("paras", [])]
    if section.get("list"):
        parts.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in section["list"]) + "</ul>")
    if section.get("countries"):
        parts.append('<ul class="countries">' + "".join(f"<li>{e(c)}</li>" for c in SCHENGEN_COUNTRIES) + "</ul>")
    parts += [f"<p>{inline(p)}</p>" for p in section.get("after", [])]
    parts.append("</section>")
    return "\n".join(parts)


def render_app(page):
    app = page["app"]
    if APP_STORE_LIVE:
        action = (f'<a class="store-badge" href="{e(store_url(page["campaign"]))}">'
                  f'<img src="/assets/app-store-badge.svg" alt="{e(app["badge_alt"])}" width="132" height="44"></a>')
    else:
        action = f'<p>{e(app["soon"])} <a href="/stayfile/">{e(app["link"])}</a></p>'
    return f"""<section class="card app-card" aria-labelledby="app-title">
<img src="/stayfile/stayfile-icon.png" alt="" width="56" height="56">
<div>
<h2 id="app-title">{e(app["title"])}</h2>
<p>{inline(app["text"])}</p>
{action}
</div>
</section>"""


def render_calculator():
    page = CALCULATOR
    url = SITE + page["path"]
    tool = page["tool"]
    banner = f'\n<meta name="apple-itunes-app" content="app-id={APP_ID}">' if APP_STORE_LIVE else ""
    faq = "\n".join(f"<details><summary>{e(q, quote=False)}</summary><p>{inline(a)}</p></details>" for q, a in page["faq"])
    sections = "\n".join(render_section(s) for s in page["sections"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(page["title"])}</title>
<meta name="description" content="{e(page["description"])}">
<link rel="canonical" href="{url}">{banner}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Stayfile">
<meta property="og:title" content="{e(page["title"])}">
<meta property="og:description" content="{e(page["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/stayfile/stayfile.css">
<link rel="stylesheet" href="/app-structure.css">
<link rel="stylesheet" href="/stayfile/schengen-calculator/calculator.css">
<link rel="icon" href="/stayfile/stayfile-icon.png">
<link rel="apple-touch-icon" href="/stayfile/stayfile-icon.png">
<script type="application/ld+json">{json_ld(page)}</script>
</head>
<body>
<a class="skip-link" href="#main-content">Skip to content</a>
<header>
<div class="wrap">
<a class="brand" href="/stayfile/" aria-label="Stayfile home"><img src="/stayfile/stayfile-icon.png" alt="" width="30" height="30"><span>Stayfile</span></a>
<nav aria-label="Main navigation">
<a href="/">All apps</a>
<a href="{page["path"]}" aria-current="page">Schengen calculator</a>
<a href="/stayfile/">Support</a>
<a href="/stayfile/privacy.html">Privacy</a>
</nav>
</div>
</header>
<main class="wrap tool-page" id="main-content">
<h1>{e(page["h1"])}</h1>
<p class="lead">{inline(page["lead"])}</p>

<div class="card calculator" id="calculator">
<h2>{e(tool["title"])}</h2>
<p>{inline(tool["hint"])}</p>
<noscript><p class="alert">{inline(tool["noscript"])}</p></noscript>
<div id="trips"></div>
<div class="actions">
<button type="button" id="add-trip">Add another trip</button>
<button type="button" id="clear-trips">Clear all</button>
</div>
<div class="field check">
<label for="check-date">Check this date</label>
<input type="date" id="check-date" min="2013-10-18" max="2100-12-31">
</div>
<hr>
<div id="result" aria-live="polite"></div>
<hr>
<h3>Plan a trip</h3>
<div class="plan">
<div class="field"><label for="plan-length">Days</label><input type="number" id="plan-length" min="1" max="90" inputmode="numeric" placeholder="14"></div>
<div class="field"><label for="plan-from">Not before</label><input type="date" id="plan-from" min="2013-10-18" max="2100-12-31"></div>
</div>
<p id="plan-result" aria-live="polite"></p>
</div>

{sections}
<section class="faq" id="faq" aria-labelledby="faq-title">
<h2 id="faq-title">{e(page["faq_title"])}</h2>
{faq}
</section>
{render_app(page)}
<p class="fine">{inline(page["fine"])}</p>
</main>
<footer>
<div class="wrap app-footer">
<nav aria-label="Footer navigation">
<a href="/">All apps</a>
<a href="/stayfile/">Support</a>
<a href="/stayfile/privacy.html">Privacy</a>
<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Terms</a>
</nav>
<a class="footer-contact" href="mailto:support@mmcapitals.com?subject=Stayfile%20Schengen%20calculator">support@mmcapitals.com</a>
<p>© 2026 Mohamed Makled</p>
</div>
</footer>
<script src="/stayfile/schengen-calculator/schengen.js"></script>
<script src="/stayfile/schengen-calculator/calculator.js"></script>
</body>
</html>
"""


def update_sitemap(page):
    """mmcapitals.com's sitemap is kept by hand; make sure the tool is in it with today's lastmod."""
    sitemap = REPO / "sitemap.xml"
    text = sitemap.read_text()
    loc = SITE + page["path"]
    entry = f"  <url><loc>{loc}</loc><lastmod>{UPDATED}</lastmod></url>\n"
    pattern = re.compile(r"[ \t]*<url>\s*<loc>" + re.escape(loc) + r"</loc>.*?</url>\n", re.S)
    text = pattern.sub(entry, text) if pattern.search(text) else text.replace("</urlset>", entry + "</urlset>")
    sitemap.write_text(text)


def local_file(ref):
    path = REPO / ref.lstrip("/")
    return path / "index.html" if ref.endswith("/") else path


def check(file, page):
    """Fail the build on the mistakes that cost rankings: H1s, schema, FAQ drift, dead local links, lengths."""
    problems = []
    doc = file.read_text()
    if len(re.findall(r"<h1[ >]", doc)) != 1:
        problems.append("needs exactly one h1")
    if len(page["title"]) > 60:
        problems.append(f"title is {len(page['title'])} chars (max 60)")
    if len(page["description"]) > 155:
        problems.append(f"description is {len(page['description'])} chars (max 155)")
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S)
    try:
        graph = json.loads(blocks[0])["@graph"]
        faq_names = [q["name"] for n in graph if n["@type"] == "FAQPage" for q in n["mainEntity"]]
        visible = [html.unescape(s) for s in re.findall(r"<summary>(.*?)</summary>", doc)]
        if faq_names != visible or not faq_names:
            problems.append("FAQ schema and visible FAQ differ")
    except (ValueError, IndexError, KeyError) as error:
        problems.append(f"JSON-LD invalid ({error})")
    for ref in re.findall(r'(?:src|href)="(/[^"#]*)"', doc):
        if not local_file(ref).exists():
            problems.append(f"broken local link {ref}")
    if not (file.parent / "og.png").exists():
        problems.append("og.png is missing")
    for word in ("—", "seamless", "effortless", "delve", "leverage", "robust", "game-chang", "crucial",
                 "elevate", "streamline", "it's not just"):
        if word in doc.lower():
            problems.append(f"contains '{word}'")
    if len(SCHENGEN_COUNTRIES) != 29:
        problems.append(f"{len(SCHENGEN_COUNTRIES)} Schengen countries listed, expected 29")
    if SITE + page["path"] not in (REPO / "sitemap.xml").read_text():
        problems.append("page is missing from sitemap.xml")
    if problems:
        print("\n".join(f"{file.relative_to(REPO)}: {p}" for p in problems))
        sys.exit(1)
    words = len(re.sub(r"<script.*?</script>|<[^>]+>", " ", doc, flags=re.S).split())
    print(f"checks passed ({words} words, title {len(page['title'])}, description {len(page['description'])})")


def main():
    out = REPO / CALCULATOR["path"].strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_calculator())
    print(f"wrote {out.relative_to(REPO)}")
    update_sitemap(CALCULATOR)
    check(out, CALCULATOR)


if __name__ == "__main__":
    main()
