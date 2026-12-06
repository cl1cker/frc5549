#!/usr/bin/env python3
"""One-time helper: insert og:/twitter meta tags into every page and emit
sitemap.xml + robots.txt. Idempotent: pages that already have og:title are
skipped. Run with: python3 add_og_meta.py
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
BASE = "https://cl1cker.github.io/frc5549"
OG_IMAGE = "assets/images/Screenshot+2025-12-04+at+9.55.55-PM-Photoroom.png"

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)
DESC_RE = re.compile(r'<meta name="description" content="(.*?)">', re.S)
DESC_ANCHOR = re.compile(r'(<meta name="description" content=".*?">)', re.S)


def page_url(page: Path) -> str:
    rel = page.relative_to(ROOT).as_posix()
    if rel == "index.html":
        return BASE + "/"
    return BASE + "/" + quote(rel[: -len("index.html")])


def build_tags(page: Path) -> str:
    text = page.read_text(encoding="utf-8")
    title = html.unescape(TITLE_RE.search(text).group(1)).strip()
    desc = html.unescape(DESC_RE.search(text).group(1)).strip()
    url = page_url(page)
    image = BASE + "/" + quote(OG_IMAGE)
    return (
        '\n<meta property="og:site_name" content="Gryphon Robotics">'
        f'\n<meta property="og:title" content="{html.escape(title, quote=True)}">'
        f'\n<meta property="og:description" content="{html.escape(desc, quote=True)}">'
        '\n<meta property="og:type" content="website">'
        f'\n<meta property="og:url" content="{url}">'
        f'\n<meta property="og:image" content="{image}">'
        f'\n<meta property="og:image:alt" content="{html.escape(title, quote=True)}">'
        '\n<meta name="twitter:card" content="summary_large_image">'
    )


def main() -> int:
    pages = sorted([ROOT / "index.html", *ROOT.glob("*/index.html")])
    updated = 0
    for page in pages:
        text = page.read_text(encoding="utf-8")
        if "og:title" in text:
            continue
        new_text, count = DESC_ANCHOR.subn(lambda m: m.group(1) + build_tags(page), text, count=1)
        if count != 1:
            print(f"SKIP (no description meta): {page.relative_to(ROOT)}", file=sys.stderr)
            continue
        page.write_text(new_text, encoding="utf-8")
        updated += 1

    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for page in pages:
        lines.append(f"  <url><loc>{page_url(page)}</loc></url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: " + BASE + "/sitemap.xml\n", encoding="utf-8")

    print(f"Updated {updated} page(s); wrote sitemap.xml and robots.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())