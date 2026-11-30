"""
schema.py — JSON-LD generators.

FORBIDDEN types (per master prompt constitution):
    Review, AggregateRating, HowTo, MedicalEntity, ratingValue, reviewRating

Used types:
    Organization, WebSite, BreadcrumbList, Article, FAQPage,
    SoftwareApplication, WebPage
"""

import json


# ============================================================================
# Wrapper — emit as <script> tag
# ============================================================================
def schema_block(obj):
    """Wrap a schema dict as a JSON-LD <script> tag."""
    _guard(obj)
    return (
        '<script type="application/ld+json">'
        + json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        + "</script>"
    )


def _guard(obj):
    """Recursive check — refuse to emit any forbidden type."""
    forbidden = {
        "Review", "AggregateRating", "HowTo", "HowToStep",
        "Rating", "MedicalEntity"
    }
    forbidden_props = {
        "aggregateRating", "review", "reviewRating", "ratingValue",
        "ratingCount", "reviewCount", "bestRating", "worstRating",
    }
    def walk(o):
        if isinstance(o, dict):
            t = o.get("@type")
            if isinstance(t, str) and t in forbidden:
                raise ValueError(f"FORBIDDEN schema type emitted: {t}")
            if isinstance(t, list) and any(x in forbidden for x in t):
                raise ValueError(f"FORBIDDEN schema type in list: {t}")
            for k in o.keys():
                if k in forbidden_props:
                    raise ValueError(f"FORBIDDEN schema property: {k}")
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for x in o:
                walk(x)
    walk(obj)


# ============================================================================
# Identity entities — Organization, WebSite
# ============================================================================
def organization(site):
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": f"{site['base_url']}/#organization",
        "name": site["name"],
        "url": site["base_url"] + "/",
        "description": site["tagline"],
    }


def website(site):
    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": f"{site['base_url']}/#website",
        "url": site["base_url"] + "/",
        "name": site["name"],
        "description": site["tagline"],
        "publisher": {"@id": f"{site['base_url']}/#organization"},
        "inLanguage": site["locale"].replace("_", "-"),
    }


# ============================================================================
# BreadcrumbList
# ============================================================================
def breadcrumb_list(items, base_url):
    """items: [{"label": "Home", "url": "/"}, ...] — same as template breadcrumb."""
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i + 1,
                "name": it["label"],
                "item": base_url + it["url"],
            }
            for i, it in enumerate(items)
        ],
    }


# ============================================================================
# Article (evergreen / telecom / PBN)
# ============================================================================
def article(*, page, site, verified_date, meta_description):
    url = site["base_url"] + page["slug"]
    return {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": page["h1"],
        "url": url,
        "datePublished": verified_date,
        "dateModified": verified_date,
        "inLanguage": site["locale"].replace("_", "-"),
        "description": meta_description,
        "author": {
            "@type": "Organization",
            "name": site["publisher_name"],
            "url": site["base_url"] + "/",
        },
        "publisher": {"@id": f"{site['base_url']}/#organization"},
        "mainEntityOfPage": {
            "@type": "WebPage",
            "@id": url,
        },
        "isPartOf": {"@id": f"{site['base_url']}/#website"},
    }


# ============================================================================
# FAQPage
# ============================================================================
def faq_page(faq_items, page_url):
    """faq_items: [{"q": "...", "a": "plain text or html-stripped"}]"""
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": page_url + "#faq",
        "mainEntity": [
            {
                "@type": "Question",
                "name": it["q"],
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": _strip_html(it["a"]),
                },
            }
            for it in faq_items
        ],
    }


# ============================================================================
# SoftwareApplication (calculators) — explicitly NO aggregateRating
# ============================================================================
def software_application(*, page, site, description):
    url = site["base_url"] + page["slug"]
    return {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": page["h1"],
        "url": url,
        "description": description,
        "applicationCategory": "UtilitiesApplication",
        "operatingSystem": "Any (browser-based)",
        "offers": {
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "PKR",
        },
        "isPartOf": {"@id": f"{site['base_url']}/#website"},
        "publisher": {"@id": f"{site['base_url']}/#organization"},
        # Deliberately no aggregateRating / no review.
    }


# ============================================================================
# Helpers
# ============================================================================
def _strip_html(s):
    """Trivial HTML strip for FAQ schema 'text' values."""
    import re
    return re.sub(r"<[^>]+>", "", s).strip()


def compose_for_article_page(*, page, site, verified_date, meta_description,
                             breadcrumb_items, faq_items=None):
    """One-call helper to build all schema blocks for an article page."""
    blocks = [
        schema_block(organization(site)),
        schema_block(website(site)),
        schema_block(breadcrumb_list(breadcrumb_items, site["base_url"])),
        schema_block(article(
            page=page, site=site,
            verified_date=verified_date,
            meta_description=meta_description,
        )),
    ]
    if faq_items:
        blocks.append(schema_block(faq_page(faq_items, site["base_url"] + page["slug"])))
    return blocks


def compose_for_calc_page(*, page, site, verified_date, meta_description,
                          breadcrumb_items, faq_items=None):
    blocks = [
        schema_block(organization(site)),
        schema_block(website(site)),
        schema_block(breadcrumb_list(breadcrumb_items, site["base_url"])),
        schema_block(software_application(
            page=page, site=site, description=meta_description,
        )),
    ]
    if faq_items:
        blocks.append(schema_block(faq_page(faq_items, site["base_url"] + page["slug"])))
    return blocks


def compose_for_home(*, site, faq_items=None):
    blocks = [
        schema_block(organization(site)),
        schema_block(website(site)),
    ]
    if faq_items:
        blocks.append(schema_block(faq_page(faq_items, site["base_url"] + "/")))
    return blocks


def compose_for_404(*, site):
    return [
        schema_block(organization(site)),
        schema_block(website(site)),
    ]
