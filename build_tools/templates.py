"""
templates.py — pure HTML rendering for Newsroom Wire components.
No content lives here. Given data → returns HTML strings.
All <form> tags forbidden (LESSON 7). Calc tools use div+input+button.
"""

import html as _html


def esc(s):
    """HTML-escape, treating None as empty."""
    if s is None:
        return ""
    return _html.escape(str(s), quote=True)


def attr(s):
    """Attribute-safe escape."""
    return esc(s).replace("\n", " ")


# ============================================================================
# HEAD
# ============================================================================
def render_head(*, page, site, canonical_url, meta_description,
                schema_blocks=(), og_image=None):
    """Build the <head> block.

    Args:
        page: dict from PAGES with at least h1, slug, type
        site: SITE dict
        canonical_url: full https URL (no trailing slash on root)
        meta_description: 140-160 char description
        schema_blocks: iterable of JSON-LD script tag strings
        og_image: optional override path
    """
    og_img = og_image or site["default_og_image"]
    title = page["h1"]
    # Title tag construction — H1 + site suffix for SERP recognition
    if page["type"] in ("home",):
        title_tag = f"{site['name']} — {site['tagline']}"
    elif page["type"] == "404":
        title_tag = f"Page Not Found — {site['name']}"
    else:
        title_tag = f"{title} | {site['name']}"

    schema_html = "\n".join(schema_blocks)

    return f"""<!DOCTYPE html>
<html lang="{esc(site['language'])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title_tag)}</title>
<meta name="description" content="{attr(meta_description)}">
<link rel="canonical" href="{esc(canonical_url)}">
<meta property="og:type" content="article">
<meta property="og:title" content="{attr(title)}">
<meta property="og:description" content="{attr(meta_description)}">
<meta property="og:url" content="{esc(canonical_url)}">
<meta property="og:site_name" content="{esc(site['name'])}">
<meta property="og:image" content="{esc(site['base_url'] + og_img)}">
<meta property="og:locale" content="{esc(site['locale'])}">
<meta name="twitter:card" content="{esc(site['twitter_card_type'])}">
<meta name="twitter:title" content="{attr(title)}">
<meta name="twitter:description" content="{attr(meta_description)}">
<meta name="twitter:image" content="{esc(site['base_url'] + og_img)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto+Slab:wght@400;700;800&family=Source+Sans+3:wght@400;600;700&family=JetBrains+Mono:wght@400;700&display=swap">
<link rel="stylesheet" href="/css/style.css">
{schema_html}
</head>
<body>"""


# ============================================================================
# MASTHEAD + DATELINE
# ============================================================================
def render_masthead(site):
    return f"""<header class="masthead">
  <div class="wrap">
    <a class="masthead-logo" href="/">{esc(site['name'])}</a>
    <span class="masthead-kicker">{esc(site['masthead_kicker'])}</span>
  </div>
</header>"""


def render_dateline(site):
    """The mono date strip — JS fills the date client-side, but we set a fallback."""
    return f"""<div class="dateline">
  <div class="wrap">
    <span data-dateline>WEDNESDAY, JUNE 3 2026</span>
    <span class="dateline-edition">{esc(site['content_dna_name'])} Edition · No. {site['site_number']:02d}</span>
  </div>
</div>"""


# ============================================================================
# NAV
# ============================================================================
def render_nav(nav_data, active_url=None):
    items_html = []
    for item in nav_data:
        children = item.get("children", [])
        url = item.get("url")
        label = item["label"]

        if children:
            child_links = "\n".join(
                f'      <a href="{esc(c["url"])}">{esc(c["label"])}</a>'
                for c in children
            )
            href_attr = f'href="{esc(url)}"' if url else 'href="#"'
            trigger_aria = ' aria-haspopup="true" aria-expanded="false"'
            items_html.append(
                f'  <li class="nav-item">\n'
                f'    <a class="nav-link" {href_attr}{trigger_aria}>{esc(label)}</a>\n'
                f'    <div class="nav-dropdown" role="menu">\n{child_links}\n    </div>\n'
                f'  </li>'
            )
        else:
            href_attr = f'href="{esc(url)}"' if url else 'href="#"'
            items_html.append(
                f'  <li class="nav-item">\n'
                f'    <a class="nav-link" {href_attr}>{esc(label)}</a>\n'
                f'  </li>'
            )

    return f"""<nav class="nav" aria-label="Primary">
  <div class="wrap">
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-list">Menu</button>
    <ul class="nav-list" id="nav-list">
{chr(10).join(items_html)}
    </ul>
  </div>
</nav>"""


# ============================================================================
# BREADCRUMB
# ============================================================================
def render_breadcrumb(items):
    """items: [{"label": "Home", "url": "/"}, ...] — last is current (no link)."""
    parts = []
    for i, it in enumerate(items):
        is_last = i == len(items) - 1
        if is_last:
            parts.append(f'<span aria-current="page">{esc(it["label"])}</span>')
        else:
            parts.append(f'<a href="{esc(it["url"])}">{esc(it["label"])}</a>')
    sep = '<span class="breadcrumb-sep">/</span>'
    return f'<nav class="breadcrumb" aria-label="Breadcrumb"><div class="article-wrap">{sep.join(parts)}</div></nav>'


# ============================================================================
# ARTICLE HEAD
# ============================================================================
def render_article_head(*, kicker, h1, verified_date, lede=None,
                        publisher_name=None, verification_label="Last verified"):
    lede_html = f'<p class="lede">{lede}</p>' if lede else ""
    pub_html = f' · <span>{esc(publisher_name)}</span>' if publisher_name else ""
    return f"""<header class="article-head">
  <p class="article-kicker">{esc(kicker)}</p>
  <h1>{esc(h1)}</h1>
  {lede_html}
  <p class="verification-line">
    <span class="v-tag">Verified</span>
    <span>{esc(verification_label)}: {esc(verified_date)}</span>{pub_html}
  </p>
</header>"""


# ============================================================================
# OFFICIAL BOX (✅ green)
# ============================================================================
def render_official_box(*, label="Official Method", body_html):
    """body_html: pre-rendered HTML inside the box."""
    return f"""<aside class="official-box" role="note">
  <span class="official-label">{esc(label)}</span>
  {body_html}
</aside>"""


# ============================================================================
# UNOFFICIAL BOX (⚠️ amber) — exposes specific scam patterns
# ============================================================================
def render_unofficial_box(*, label="Unofficial Methods People Try", items):
    """items: [{"claim": "...", "reality": "..."}, ...]"""
    item_html = []
    for it in items:
        item_html.append(
            f'<div class="unofficial-item">\n'
            f'  <p class="claim"><span class="claim-label">What they say:</span>{esc(it["claim"])}</p>\n'
            f'  <p class="reality"><span class="reality-label">Reality:</span>{esc(it["reality"])}</p>\n'
            f'</div>'
        )
    return f"""<aside class="unofficial-box" role="note">
  <span class="unofficial-label">{esc(label)}</span>
{chr(10).join(item_html)}
</aside>"""


# ============================================================================
# PACKAGE / COMPARISON TABLE
# ============================================================================
def render_pkg_table(*, headers, rows, caption=None):
    """headers: ["Col 1", "Col 2"]; rows: [["v1", "v2"], ...]"""
    caption_html = f'<caption class="muted-label">{esc(caption)}</caption>' if caption else ""
    thead = "<tr>" + "".join(f"<th>{esc(h)}</th>" for h in headers) + "</tr>"
    tbody_rows = []
    for row in rows:
        tds = "".join(f"<td>{esc(cell)}</td>" for cell in row)
        tbody_rows.append(f"<tr>{tds}</tr>")
    return f"""<div class="pkg-table-wrap">
  <table class="pkg-table">
    {caption_html}
    <thead>{thead}</thead>
    <tbody>
{chr(10).join('      ' + r for r in tbody_rows)}
    </tbody>
  </table>
</div>"""


# ============================================================================
# FAQ ACCORDION
# ============================================================================
def render_faq(*, items, title="Frequently Asked Questions", start_open_first=False):
    """items: [{"q": "...", "a": "..." (plain text or HTML)}, ...]"""
    if not items:
        return ""
    out = []
    for i, it in enumerate(items, start=1):
        num = f"Q.{i:02d}"
        expanded = "true" if (start_open_first and i == 1) else "false"
        out.append(
            f'  <div class="faq-item">\n'
            f'    <button class="faq-q" type="button" aria-expanded="{expanded}" id="faq-q-{i}">\n'
            f'      <span class="faq-q-num">{num}</span>{esc(it["q"])}\n'
            f'    </button>\n'
            f'    <div class="faq-a" role="region" aria-labelledby="faq-q-{i}">\n'
            f'      <div class="faq-a-inner">{it["a"]}</div>\n'
            f'    </div>\n'
            f'  </div>'
        )
    return f"""<section class="faq" aria-label="Frequently Asked Questions">
  <h2 class="faq-title">{esc(title)}</h2>
{chr(10).join(out)}
</section>"""


# ============================================================================
# CALCULATOR TOOL — div + input + button (NO <form>)
# ============================================================================
def render_calc_tool(*, calc_id, title, fields, button_label="Calculate",
                     result_label="Result"):
    """fields: [{"id": "...", "label": "...", "type": "number|select", "min": ..., "max": ..., "step": ..., "default": ..., "placeholder": ..., "options": [{"value":..., "label":...}]}]"""
    field_html = []
    for f in fields:
        field_id = f"{calc_id}-{f['id']}"
        if f.get("type") == "select":
            opt_html = "\n".join(
                f'      <option value="{esc(o["value"])}">{esc(o["label"])}</option>'
                for o in f.get("options", [])
            )
            input_html = f'<select id="{field_id}" data-field="{esc(f["id"])}">\n{opt_html}\n    </select>'
        else:
            attrs = []
            if "min" in f:         attrs.append(f'min="{f["min"]}"')
            if "max" in f:         attrs.append(f'max="{f["max"]}"')
            if "step" in f:        attrs.append(f'step="{f["step"]}"')
            if "default" in f:     attrs.append(f'value="{f["default"]}"')
            if "placeholder" in f: attrs.append(f'placeholder="{esc(f["placeholder"])}"')
            attr_str = " ".join(attrs)
            input_html = f'<input id="{field_id}" type="{f.get("type", "number")}" data-field="{esc(f["id"])}" {attr_str} inputmode="decimal">'
        help_html = f'<small class="text-mute">{esc(f["help"])}</small>' if f.get("help") else ""
        field_html.append(
            f'  <div class="calc-field">\n'
            f'    <label for="{field_id}">{esc(f["label"])}</label>\n'
            f'    {input_html}\n'
            f'    {help_html}\n'
            f'  </div>'
        )

    return f"""<div class="calc-tool" data-calc="{esc(calc_id)}">
  <div class="calc-tool-title">{esc(title)}</div>
{chr(10).join(field_html)}
  <button class="calc-btn" type="button" data-calc-action="compute">{esc(button_label)}</button>
  <div class="calc-result" role="status" aria-live="polite" hidden>
    <span class="calc-result-label">{esc(result_label)}</span>
    <div class="calc-result-value" data-calc-output="primary">—</div>
    <div class="calc-result-detail" data-calc-output="detail"></div>
  </div>
</div>"""


# ============================================================================
# HERO (homepage)
# ============================================================================
def render_hero(*, tag, headline, lede, cta_label=None, cta_url=None):
    tag_html = f'<span class="hero-tag">{esc(tag)}</span>' if tag else ""
    cta_html = ""
    if cta_label and cta_url:
        cta_html = f'<p style="margin-top:1.4rem;"><a href="{esc(cta_url)}" class="hero-cta">{esc(cta_label)} →</a></p>'
    return f"""<section class="hero">
  <div class="hub-wrap">
    {tag_html}
    <h1>{esc(headline)}</h1>
    <p class="hero-lede">{lede}</p>
    {cta_html}
  </div>
</section>"""


# ============================================================================
# CATEGORY GRID (homepage)
# ============================================================================
def render_cat_grid(cards):
    """cards: [{"kicker": "...", "title": "...", "url": "/...", "desc": "...", "count": N}, ...]"""
    parts = []
    for c in cards:
        count_html = f'<span class="cat-card-count">{c["count"]} pages</span>' if c.get("count") else ""
        parts.append(
            f'  <article class="cat-card">\n'
            f'    <div class="cat-card-kicker">{esc(c["kicker"])}</div>\n'
            f'    <h3><a href="{esc(c["url"])}">{esc(c["title"])}</a></h3>\n'
            f'    <p class="cat-card-desc">{esc(c["desc"])}</p>\n'
            f'    {count_html}\n'
            f'  </article>'
        )
    return f'<div class="cat-grid">\n{chr(10).join(parts)}\n</div>'


# ============================================================================
# FOOTER
# ============================================================================
def render_footer(site, columns):
    """columns: [{"title": "...", "links": [{"label": ..., "url": ...}]}]
    First column is reserved for the brand block — pass 3 additional columns."""
    col_html = [
        f'  <div>\n'
        f'    <span class="footer-brand">{esc(site["name"])}</span>\n'
        f'    <p class="footer-tagline">{esc(site["tagline"])}</p>\n'
        f'  </div>'
    ]
    for c in columns:
        links = "\n".join(
            f'    <a href="{esc(link["url"])}">{esc(link["label"])}</a>'
            for link in c["links"]
        )
        col_html.append(
            f'  <div>\n'
            f'    <h4>{esc(c["title"])}</h4>\n'
            f'{links}\n'
            f'  </div>'
        )
    year = "2026"
    return f"""<footer class="footer">
  <div class="wrap">
{chr(10).join(col_html)}
  </div>
  <div class="wrap">
    <p class="footer-bottom">© {year} {esc(site['name'])} · {esc(site['tagline'])}</p>
  </div>
</footer>"""


# ============================================================================
# PAGE SHELL — wraps everything
# ============================================================================
def render_page_shell(*, head_html, body_html, scripts_html=""):
    """Compose the whole page. Body content goes inside <main>."""
    return f"""{head_html}
{body_html}
<script src="/js/main.js" defer></script>
{scripts_html}
</body>
</html>"""


# ============================================================================
# Small helpers
# ============================================================================
def main_open(extra_class=""):
    cls = f" {extra_class}" if extra_class else ""
    return f'<main class="site-main{cls}">'


def main_close():
    return "</main>"


def article_open():
    return '<article class="article-wrap">'


def article_close():
    return "</article>"


def section(content_html, wrap="article-wrap"):
    """Wrap arbitrary content in a constrained section wrap."""
    return f'<section><div class="{wrap}">{content_html}</div></section>'
