"""
build.py — orchestrator.

Walks the PAGES registry, renders every page that has content,
writes to dist/ in Cloudflare Pages layout:

    dist/
      index.html               (from /)
      404.html                 (from /404.html)
      <slug>/index.html        (from /<slug>/)
      css/style.css
      js/main.js
      js/calculators.js
      sitemap.xml
      robots.txt
      _redirects
      _headers

Pages without content yet are skipped with a log line. Use this to
build incrementally as content modules land.
"""

import shutil
import sys
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from config import PAGES, SITE
from build_tools.content_engine import (
    has_content, loaded_modules, loaded_pids, validate_against_pages,
    cross_page_duplicate_faqs,
)
from build_tools.render import render_page


DIST = ROOT / "dist"
ASSETS = ROOT / "assets"


def _output_path_for_slug(slug):
    """Map a slug to its dist/ output file path."""
    if slug == "/":
        return DIST / "index.html"
    if slug == "/404.html":
        return DIST / "404.html"
    # /foo-bar/  →  dist/foo-bar/index.html
    inner = slug.strip("/")
    return DIST / inner / "index.html"


def clean_dist():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True, exist_ok=True)


def copy_assets():
    # CSS
    css_dst = DIST / "css"
    css_dst.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ASSETS / "css" / "style.css", css_dst / "style.css")

    # JS
    js_dst = DIST / "js"
    js_dst.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ASSETS / "js" / "main.js", js_dst / "main.js")

    # calculators.js will land here in a later run; we create an empty stub
    # so calc pages don't 404 on script load.
    calc_js = js_dst / "calculators.js"
    if not calc_js.exists():
        calc_js.write_text(
            "/* calculators.js — populated in Run 8.x (calc batch) */\n"
            "(function(){})();\n"
        )


def write_sitemap():
    """Simple sitemap.xml — all pages with content + planned pages.
    For Run 2.x we include every page in PAGES so the structure is complete."""
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemap.org/schemas/sitemap/0.9">']
    today = datetime.utcnow().strftime("%Y-%m-%d")
    for pid, page in PAGES.items():
        if page["type"] == "404":
            continue
        url = SITE["base_url"] + page["slug"]
        priority = "1.0" if page["type"] == "home" else \
                   "0.8" if page["type"] in ("evergreen", "telecom") else \
                   "0.7" if page["type"] == "calc" else "0.6"
        lines.append("  <url>")
        lines.append(f"    <loc>{url}</loc>")
        lines.append(f"    <lastmod>{today}</lastmod>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    (DIST / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")


def write_robots():
    txt = (
        "User-agent: *\n"
        "Allow: /\n"
        f"\nSitemap: {SITE['base_url']}/sitemap.xml\n"
    )
    (DIST / "robots.txt").write_text(txt, encoding="utf-8")


def write_redirects():
    """Cloudflare Pages _redirects — trailing-slash normalization + .html strip."""
    lines = [
        "# europeanunion.pk — Cloudflare Pages redirects",
        "# Canonical URLs end with / (except /404.html). Strip .html from any /page.html.",
        "",
        "/*.html  /:splat/  301",
        "",
        "# 404 handler",
        "/*  /404.html  404",
    ]
    (DIST / "_redirects").write_text("\n".join(lines), encoding="utf-8")


def write_headers():
    """Cloudflare Pages _headers — basic security + cache hints."""
    txt = (
        "/*\n"
        "  X-Content-Type-Options: nosniff\n"
        "  Referrer-Policy: strict-origin-when-cross-origin\n"
        "  X-Frame-Options: SAMEORIGIN\n"
        "  Permissions-Policy: geolocation=(), microphone=(), camera=()\n"
        "\n"
        "/css/*\n"
        "  Cache-Control: public, max-age=31536000, immutable\n"
        "\n"
        "/js/*\n"
        "  Cache-Control: public, max-age=31536000, immutable\n"
    )
    (DIST / "_headers").write_text(txt, encoding="utf-8")


# ============================================================================
# Main build
# ============================================================================
def build_all(strict=False, verbose=True):
    """Render every page that has content. Skip the rest with a log line.

    strict=True   → fail if any page in PAGES is missing content.
    """
    clean_dist()
    copy_assets()

    rendered = []
    skipped = []
    errors = []

    for pid, page in PAGES.items():
        if not has_content(pid):
            skipped.append(pid)
            if verbose:
                print(f"  skip   {pid:<6} {page['slug']}  (no content)")
            continue
        try:
            html = render_page(pid)
            out = _output_path_for_slug(page["slug"])
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(html, encoding="utf-8")
            rendered.append(pid)
            if verbose:
                print(f"  render {pid:<6} → {out.relative_to(DIST)}")
        except Exception as e:
            errors.append((pid, str(e)))
            print(f"  ERROR  {pid}: {e}", file=sys.stderr)

    write_sitemap()
    write_robots()
    write_redirects()
    write_headers()

    # Content engine post-checks
    extra, missing = validate_against_pages(PAGES)
    dup_faqs = cross_page_duplicate_faqs()

    print()
    print("=" * 64)
    print(f"  Build summary")
    print("=" * 64)
    print(f"  Rendered:  {len(rendered)}")
    print(f"  Skipped:   {len(skipped)}")
    print(f"  Errors:    {len(errors)}")
    print(f"  Loaded content modules: {len(loaded_modules())}")
    if extra:
        print(f"  ⚠ Content registered for unknown PIDs: {extra}")
    if dup_faqs:
        print(f"  ⚠ Cross-page duplicate FAQs: {len(dup_faqs)} (need to vary per page — LESSON 2)")
        for (q, a), n in list(dup_faqs.items())[:5]:
            print(f"      [{n}×] Q={q[:50]!r}  A={a[:40]!r}")
    if errors:
        print()
        print("  ❌ Errors:")
        for pid, msg in errors:
            print(f"    {pid}: {msg}")

    if strict and skipped:
        print(f"\n  ❌ STRICT: {len(skipped)} pages missing content")
        return False
    if errors:
        return False
    print("  ✅ Build complete")
    return True


if __name__ == "__main__":
    # Load any content modules registered with the engine.
    # For runs 2.2+ this will import content packages.
    try:
        import content  # content/__init__.py registers all modules
    except ImportError:
        pass

    ok = build_all(strict=False, verbose=True)
    sys.exit(0 if ok else 1)
