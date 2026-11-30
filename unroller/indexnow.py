#!/usr/bin/env python3
"""Tell IndexNow (Bing, Yandex, Seznam, ...) which unroller.app pages changed, after they are live.

Bing's index feeds ChatGPT search and Copilot, so a page Bing knows about sooner can be cited sooner.
Google does not use IndexNow; it reads the sitemap.

  python3 unroller/indexnow.py --range <before>..<after>   # pages whose HTML changed in these commits
  python3 unroller/indexnow.py --all                       # every URL in the sitemap
  add --dry-run to only print the URLs

The GitHub Action .github/workflows/indexnow.yml runs it on every push to main.
"""
import argparse
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content import INDEXNOW_KEY, SITE  # noqa: E402

ROOT = Path(__file__).resolve().parent
HOST = SITE.split("://", 1)[1]
# Cloudflare's bot check answers Python's default "Python-urllib" agent with 403, so name ourselves.
UA = {"User-Agent": "unroller-indexnow/1.0 (+https://unroller.app)"}


def changed_urls(rev_range):
    """Map changed unroller/**/index.html files to their public URL (unroller/x/index.html -> /x/)."""
    files = subprocess.run(["git", "diff", "--name-only", "--diff-filter=AM", rev_range],
                           capture_output=True, text=True, check=True).stdout.split()
    urls = []
    for f in files:
        m = re.fullmatch(r"unroller/(.*?)index\.html", f)
        if m:
            urls.append(f"{SITE}/{m.group(1)}")
    return urls


def sitemap_urls():
    return re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text())


def wait_until_live(urls, timeout=900):
    """Cloudflare Pages deploys in parallel to this job; submit only once the key file and pages answer 200."""
    pending = [f"{SITE}/{INDEXNOW_KEY}.txt"] + urls
    deadline = time.time() + timeout
    while pending and time.time() < deadline:
        still = []
        for url in pending:
            try:
                with urllib.request.urlopen(urllib.request.Request(url, method="HEAD", headers=UA), timeout=20) as r:
                    ok = r.status == 200
            except urllib.error.URLError:
                ok = False
            if not ok:
                still.append(url)
        pending = still
        if pending:
            time.sleep(20)
    if pending:
        sys.exit(f"not live after {timeout}s: {pending}")


def submit(urls):
    body = {"host": HOST, "key": INDEXNOW_KEY, "keyLocation": f"{SITE}/{INDEXNOW_KEY}.txt", "urlList": urls}
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json; charset=utf-8", **UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: HTTP {r.status} for {len(urls)} URLs")
    except urllib.error.HTTPError as error:  # 200/202 = accepted; 403 = key not found; 422 = URL/host mismatch
        sys.exit(f"IndexNow rejected the submission: HTTP {error.code} {error.read()[:200]!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--range", help="git revision range, e.g. abc123..def456")
    group.add_argument("--all", action="store_true", help="submit every sitemap URL")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    urls = sitemap_urls() if args.all else changed_urls(args.range)
    if not urls:
        print("no changed unroller.app pages")
        return
    print("\n".join(urls))
    if not args.dry_run:
        wait_until_live(urls)
        submit(urls)


if __name__ == "__main__":
    main()
