"""
render.py — page-type-specific renderers.

Each renderer pulls content from the engine, composes templates,
generates schema, and returns a full HTML document string.
"""

import sys
from pathlib import Path

# Make sure imports work whether called from build_tools/ or project root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config import PAGES, SITE, NAV, CATEGORIES, CONTENT_DNA
from build_tools import templates as T
from build_tools import schema as S
from build_tools.content_engine import get_content


# ============================================================================
# Helpers
# ============================================================================
def _canonical(slug):
    base = SITE["base_url"]
    if slug == "/":
        return base + "/"
    return base + slug


def _breadcrumb_items(page):
    """Build breadcrumb [{label,url}] for a page."""
    if page["type"] in ("home", "404"):
        return []
    cat = page["category"]
    cat_label = CATEGORIES[cat]["label"]
    # Category breadcrumb URL: a few categories have a natural hub
    cat_hub_urls = {
        "cm-punjab": "/all-cm-punjab-schemes/",
    }
    cat_url = cat_hub_urls.get(cat, "/")
    items = [
        {"label": "Home", "url": "/"},
        {"label": cat_label, "url": cat_url},
        {"label": page["h1"], "url": page["slug"]},
    ]
    # If the page IS the hub, drop the duplicate
    if page["slug"] == cat_url:
        items.pop(1)
    return items


def _default_verified_date(content):
    """Resolve verified date — content override or SITE default."""
    return content.get("verified_date") or SITE["build_date"]


def _kicker_for(page, content):
    """Resolve the small label above H1."""
    if content.get("kicker"):
        return content["kicker"]
    return CATEGORIES.get(page["category"], {}).get("kicker", "Article")


# ============================================================================
# ARTICLE PAGE — evergreen + telecom (uses Content DNA)
# ============================================================================
def render_article_page(pid):
    page = PAGES[pid]
    content = get_content(pid)
    verified = _default_verified_date(content)
    canonical = _canonical(page["slug"])
    bc = _breadcrumb_items(page)

    # ---- Schema blocks ----
    schema_blocks = S.compose_for_article_page(
        page=page, site=SITE,
        verified_date=verified,
        meta_description=content["meta_description"],
        breadcrumb_items=bc,
        faq_items=content.get("faq"),
    )

    # ---- Body — Content DNA section order ----
    body_parts = []
    body_parts.append(T.render_breadcrumb(bc))
    body_parts.append(T.main_open())
    body_parts.append(T.article_open())

    body_parts.append(T.render_article_head(
        kicker=_kicker_for(page, content),
        h1=page["h1"],
        verified_date=verified,
        lede=content.get("lede"),
        publisher_name=SITE["publisher_name"],
        verification_label=SITE["verification_label"],
    ))

    # 1. Intro
    if content.get("intro"):
        body_parts.append(f'<div class="intro">{content["intro"]}</div>')

    # 2. Official method box
    if content.get("official"):
        body_parts.append(T.render_official_box(
            label=content["official"].get("label", "Official Method"),
            body_html=content["official"]["body_html"],
        ))

    # 3. Unofficial methods box
    if content.get("unofficial"):
        body_parts.append(T.render_unofficial_box(
            label=content["unofficial"].get("label", "Unofficial Methods People Try"),
            items=content["unofficial"]["items"],
        ))

    # 4. Why official safer
    if content.get("why_official_safer"):
        body_parts.append(
            '<h2>Why the Official Way Is Safer</h2>'
            + content["why_official_safer"]
        )

    # 5. Full official guide — step blocks
    if content.get("full_guide"):
        body_parts.append(f'<h2>{content.get("full_guide_h2", "Step-by-Step: The Official Way")}</h2>')
        for step in content["full_guide"]:
            h3 = step.get("h3")
            if h3:
                body_parts.append(f'<h3>{T.esc(h3)}</h3>')
            body_parts.append(step.get("body_html", ""))

    # 6. Supporting detail — can be HTML or a table dict
    if content.get("supporting"):
        sup = content["supporting"]
        if isinstance(sup, dict) and sup.get("type") == "table":
            body_parts.append(f'<h2>{T.esc(sup.get("h2", "Details"))}</h2>')
            body_parts.append(T.render_pkg_table(
                headers=sup["headers"],
                rows=sup["rows"],
                caption=sup.get("caption"),
            ))
            if sup.get("after_html"):
                body_parts.append(sup["after_html"])
        else:
            body_parts.append(sup)  # raw HTML

    # 7. FAQ
    if content.get("faq"):
        body_parts.append(T.render_faq(items=content["faq"]))

    body_parts.append(T.article_close())
    body_parts.append(T.main_close())

    return _wrap_page(
        page=page,
        meta_description=content["meta_description"],
        canonical=canonical,
        schema_blocks=schema_blocks,
        body_inner="\n".join(body_parts),
    )


# ============================================================================
# CALCULATOR PAGE
# ============================================================================
def render_calc_page(pid):
    page = PAGES[pid]
    content = get_content(pid)
    if not page.get("calc_id"):
        raise AssertionError(f"Calc page {pid} missing calc_id in PAGES")
    verified = _default_verified_date(content)
    canonical = _canonical(page["slug"])
    bc = _breadcrumb_items(page)

    schema_blocks = S.compose_for_calc_page(
        page=page, site=SITE,
        verified_date=verified,
        meta_description=content["meta_description"],
        breadcrumb_items=bc,
        faq_items=content.get("faq"),
    )

    body_parts = [
        T.render_breadcrumb(bc),
        T.main_open(),
        T.article_open(),
        T.render_article_head(
            kicker=_kicker_for(page, content),
            h1=page["h1"],
            verified_date=verified,
            lede=content.get("lede"),
            publisher_name=SITE["publisher_name"],
            verification_label=SITE["verification_label"],
        ),
    ]

    if content.get("intro"):
        body_parts.append(f'<div class="intro">{content["intro"]}</div>')

    # The calculator itself
    calc_cfg = content["calc_config"]
    body_parts.append(T.render_calc_tool(
        calc_id=page["calc_id"],
        title=calc_cfg.get("title", "Calculator"),
        fields=calc_cfg["fields"],
        button_label=calc_cfg.get("button_label", "Calculate"),
        result_label=calc_cfg.get("result_label", "Result"),
    ))

    if content.get("explainer"):
        body_parts.append('<h2>How This Calculator Works</h2>')
        body_parts.append(content["explainer"])

    if content.get("official"):
        body_parts.append(T.render_official_box(
            label=content["official"].get("label", "Official Source"),
            body_html=content["official"]["body_html"],
        ))

    if content.get("unofficial"):
        body_parts.append(T.render_unofficial_box(
            label=content["unofficial"].get("label", "Common Misconceptions"),
            items=content["unofficial"]["items"],
        ))

    if content.get("supporting"):
        sup = content["supporting"]
        if isinstance(sup, dict) and sup.get("type") == "table":
            body_parts.append(f'<h2>{T.esc(sup.get("h2", "Reference"))}</h2>')
            body_parts.append(T.render_pkg_table(
                headers=sup["headers"], rows=sup["rows"],
                caption=sup.get("caption"),
            ))
        else:
            body_parts.append(sup)

    if content.get("faq"):
        body_parts.append(T.render_faq(items=content["faq"]))

    body_parts.append(T.article_close())
    body_parts.append(T.main_close())

    # Calculator JS — page-level reference to the global calculators.js
    scripts = '<script src="/js/calculators.js" defer></script>'

    return _wrap_page(
        page=page,
        meta_description=content["meta_description"],
        canonical=canonical,
        schema_blocks=schema_blocks,
        body_inner="\n".join(body_parts),
        scripts_html=scripts,
    )


# ============================================================================
# PBN PAGE — editorial structure, with embedded backlink
# ============================================================================
def render_pbn_page(pid):
    page = PAGES[pid]
    content = get_content(pid)
    verified = _default_verified_date(content)
    canonical = _canonical(page["slug"])
    bc = [
        {"label": "Home", "url": "/"},
        {"label": "Articles", "url": "/"},
        {"label": page["h1"], "url": page["slug"]},
    ]

    schema_blocks = S.compose_for_article_page(
        page=page, site=SITE,
        verified_date=verified,
        meta_description=content["meta_description"],
        breadcrumb_items=bc,
        faq_items=content.get("faq"),
    )

    # The backlink anchor & target from PAGES
    anchor_html = f'<a href="{T.esc(page["target"])}">{T.esc(page["anchor"])}</a>'

    body_parts = [
        T.render_breadcrumb(bc),
        T.main_open(),
        T.article_open(),
        T.render_article_head(
            kicker=_kicker_for(page, content),
            h1=page["h1"],
            verified_date=verified,
            lede=content.get("lede"),
            publisher_name=SITE["publisher_name"],
            verification_label=SITE["verification_label"],
        ),
    ]

    if content.get("intro"):
        body_parts.append(f'<div class="intro">{content["intro"]}</div>')

    # body_sections: [{"h2": ..., "body_html": ..., "contains_backlink": bool}]
    sections = content.get("body_sections", [])
    for sec in sections:
        if sec.get("h2"):
            body_parts.append(f'<h2>{T.esc(sec["h2"])}</h2>')
        body_html = sec.get("body_html", "")
        if sec.get("contains_backlink"):
            # Substitute {anchor_html} placeholder
            body_html = body_html.replace("{anchor_html}", anchor_html)
        body_parts.append(body_html)

    if content.get("faq"):
        body_parts.append(T.render_faq(items=content["faq"]))

    body_parts.append(T.article_close())
    body_parts.append(T.main_close())

    return _wrap_page(
        page=page,
        meta_description=content["meta_description"],
        canonical=canonical,
        schema_blocks=schema_blocks,
        body_inner="\n".join(body_parts),
    )


# ============================================================================
# HOMEPAGE
# ============================================================================
def render_home(pid="HOME"):
    page = PAGES[pid]
    content = get_content(pid)
    canonical = _canonical(page["slug"])

    schema_blocks = S.compose_for_home(site=SITE, faq_items=content.get("faq"))

    body_parts = [
        T.render_hero(
            tag=content["hero"]["tag"],
            headline=content["hero"]["headline"],
            lede=content["hero"]["lede"],
            cta_label=content["hero"].get("cta_label"),
            cta_url=content["hero"].get("cta_url"),
        ),
        T.main_open(),
    ]

    if content.get("categories_intro"):
        body_parts.append(f'<section class="site-section"><div class="hub-wrap">'
                          f'<h2>{T.esc(content.get("categories_h2", "Browse by Section"))}</h2>'
                          f'{content["categories_intro"]}</div></section>')

    if content.get("category_cards"):
        body_parts.append('<section class="site-section"><div class="hub-wrap">')
        body_parts.append(T.render_cat_grid(content["category_cards"]))
        body_parts.append('</div></section>')

    if content.get("trust_section"):
        body_parts.append(
            f'<section class="site-section"><div class="article-wrap">'
            f'<h2>{T.esc(content.get("trust_h2", "How We Verify"))}</h2>'
            f'{content["trust_section"]}'
            f'</div></section>'
        )

    if content.get("featured_section_html"):
        body_parts.append(content["featured_section_html"])

    if content.get("faq"):
        body_parts.append('<section class="site-section"><div class="article-wrap">')
        body_parts.append(T.render_faq(items=content["faq"]))
        body_parts.append('</div></section>')

    body_parts.append(T.main_close())

    return _wrap_page(
        page=page,
        meta_description=content["meta_description"],
        canonical=canonical,
        schema_blocks=schema_blocks,
        body_inner="\n".join(body_parts),
    )


# ============================================================================
# 404
# ============================================================================
def render_404(pid="P404"):
    page = PAGES[pid]
    content = get_content(pid)
    canonical = SITE["base_url"] + "/404.html"
    schema_blocks = S.compose_for_404(site=SITE)

    body_parts = [
        T.main_open(),
        '<section class="site-section"><div class="article-wrap">',
        T.render_article_head(
            kicker="Error 404",
            h1=content.get("headline", page["h1"]),
            verified_date=SITE["build_date"],
            lede=content.get("lede"),
            publisher_name=SITE["publisher_name"],
        ),
    ]
    if content.get("body_html"):
        body_parts.append(content["body_html"])
    if content.get("suggested_links"):
        items = "\n".join(
            f'<li><a href="{T.esc(l["url"])}">{T.esc(l["label"])}</a></li>'
            for l in content["suggested_links"]
        )
        body_parts.append(f'<h2>Try one of these instead</h2><ul>{items}</ul>')
    body_parts.append('</div></section>')
    body_parts.append(T.main_close())

    return _wrap_page(
        page=page,
        meta_description=content["meta_description"],
        canonical=canonical,
        schema_blocks=schema_blocks,
        body_inner="\n".join(body_parts),
    )


# ============================================================================
# Page shell wrapper — head + nav + body + footer
# ============================================================================
def _default_footer_columns():
    """Build the 3 footer columns (after the brand block)."""
    return [
        {
            "title": "Top Sections",
            "links": [
                {"label": "Telecom Packages",     "url": "/jazz-internet-packages/"},
                {"label": "BISP / 8171",          "url": "/bisp-eligibility-check-8171/"},
                {"label": "Electricity Bill",     "url": "/lesco-bill-online-check/"},
                {"label": "Driving License",      "url": "/driving-license-apply-online-punjab/"},
                {"label": "Net Metering",         "url": "/net-metering-apply-pakistan/"},
            ],
        },
        {
            "title": "Most Used",
            "links": [
                {"label": "Income Tax Filing",    "url": "/file-income-tax-return-online/"},
                {"label": "PTA Phone Register",   "url": "/register-phone-pta-dirbs/"},
                {"label": "CNIC Renewal",         "url": "/cnic-renewal-online-nadra/"},
                {"label": "Passport Renewal",     "url": "/passport-renewal-online-pakistan/"},
                {"label": "Vehicle Verification", "url": "/mtmis-vehicle-verification-punjab/"},
            ],
        },
        {
            "title": "Tools",
            "links": [
                {"label": "Electricity Bill Calc","url": "/electricity-bill-calculator/"},
                {"label": "Income Tax Calc",      "url": "/income-tax-calculator/"},
                {"label": "Zakat Calc",           "url": "/zakat-calculator/"},
                {"label": "PTA Tax Calc",         "url": "/pta-tax-calculator/"},
                {"label": "Sqft → Marla",         "url": "/sqft-to-marla-converter/"},
            ],
        },
    ]


def _wrap_page(*, page, meta_description, canonical, schema_blocks,
               body_inner, scripts_html=""):
    head_html = T.render_head(
        page=page, site=SITE,
        canonical_url=canonical,
        meta_description=meta_description,
        schema_blocks=schema_blocks,
    )
    body_html = (
        T.render_masthead(SITE)
        + T.render_dateline(SITE)
        + T.render_nav(NAV, active_url=page["slug"])
        + body_inner
        + T.render_footer(SITE, _default_footer_columns())
    )
    return T.render_page_shell(
        head_html=head_html,
        body_html=body_html,
        scripts_html=scripts_html,
    )


# ============================================================================
# Dispatcher
# ============================================================================
def render_page(pid):
    page = PAGES[pid]
    t = page["type"]
    if t in ("evergreen", "telecom"):
        return render_article_page(pid)
    elif t == "calc":
        return render_calc_page(pid)
    elif t == "pbn":
        return render_pbn_page(pid)
    elif t == "home":
        return render_home(pid)
    elif t == "404":
        return render_404(pid)
    else:
        raise ValueError(f"Unknown page type '{t}' for PID '{pid}'")
