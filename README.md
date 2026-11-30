# europeanunion.pk — Build State

**Site 15 of 16** · Pakistani Informational PBN
**Content DNA:** Official vs Unofficial
**Design:** Newsroom Wire

## Project layout

```
eu/
├── config.py                  # SITE, VOICE, CONTENT_DNA, NAV, PAGES (294), CATEGORIES
├── validate.py                # 11-check foundation validator
├── assets/
│   ├── css/style.css          # Newsroom Wire design system
│   └── js/main.js             # nav, FAQ, dateline, smooth scroll
├── build_tools/
│   ├── templates.py           # HTML component renderers (masthead, official/unofficial boxes, FAQ, calc, etc)
│   ├── schema.py              # JSON-LD generators (Organization, WebSite, Breadcrumb, Article, FAQPage, SoftwareApplication only)
│   ├── content_engine.py      # PID→content registry with shape assertions (LESSON 6)
│   ├── render.py              # page-type-specific renderers
│   ├── build.py               # build orchestrator → dist/
│   └── smoke_test.py          # end-to-end pipeline verification (stub content for 5 page types)
├── content/                   # production content modules (populated runs 2.2+)
└── dist/                      # cloudflare pages output
```

## Runs completed

### Run 1.1 — Foundation
- `config.py` with all 294 page entries (PIDs T1-T18, A1-A28, B1-B15, C1-C25, D1-D13, E1-E15, F1-F13, G1-G18, H1-H15, I1-I14, J1-J12, K1-K14, L1-L16, M1-M12, N1-N40, P1-P24, HOME, P404)
- Voice persona (23 banned phrases, Pakistani English vocab)
- Content DNA spec (7-section structure)
- Foundation validator
- Newsroom Wire CSS + main.js

### Run 2.1 — Templates + content engine
- Pure HTML component templates (no `<form>` anywhere)
- JSON-LD schema generators with guardrail that refuses Review / AggregateRating / HowTo at emit time
- Content engine with PID-keyed registry, shape assertions, cross-page FAQ duplicate detection
- Page renderers per type (article, calc, pbn, home, 404)
- Build orchestrator (writes Cloudflare Pages layout incl. _redirects, _headers, robots, sitemap)
- Smoke test that proves the pipeline end-to-end with stub content for HOME / B1 / N17 / P1 / P404

## How to verify

```bash
# 1. Foundation valid?
python3 validate.py
#   → ✅ FOUNDATION OK — 294 pages, 0 errors, 0 warnings

# 2. Pipeline works end-to-end?
python3 -m build_tools.smoke_test
#   → renders 5 pages (HOME, B1, N17, P1, P404) into dist/
#   → 289 skipped (no content yet)
#   → ✅ Build complete

# 3. Open the smoke-test output in a browser:
#    dist/index.html                                       (Newsroom Wire homepage)
#    dist/bisp-eligibility-check-8171/index.html           (Content DNA in action: Official + Unofficial boxes, FAQ)
#    dist/zakat-calculator/index.html                      (calculator with div+input+button — no <form>)
#    dist/3-marla-house-construction-cost-dha-lahore/index.html  (PBN with embedded backlink)
#    dist/404.html
```

## Constitution checks passing on smoke build

| Check                                     | Result |
|-------------------------------------------|--------|
| `<form>` elements                         | 0 ✓    |
| Review / AggregateRating / HowTo in JSON-LD | 0 ✓    |
| `aggregateRating` property                | 0 ✓    |
| Canonicals end with `/` (except 404.html) | ✓      |
| Schema emitted: Organization, WebSite, BreadcrumbList, Article, FAQPage, SoftwareApplication, Question, Answer, ListItem, WebPage, Offer | ✓ |
| PBN backlink: anchor + target + no rel=nofollow/sponsored | ✓ |

## Next — Run 2.2

Production content for **HOME + P404** (replaces smoke stubs). Then Run 3.x starts the telecom batch.

Content modules follow this pattern:

```python
# content/bisp.py
PAGE_CONTENT = {
    "B1": { "meta_description": "...", "intro": "...", "official": {...}, "unofficial": {...}, ... },
    "B2": { ... },
    ...
}
```

Loaded centrally via `content/__init__.py`:

```python
from build_tools.content_engine import register_module
register_module("content.bisp")
register_module("content.cm_punjab")
# ...
```

Each batch of ~10 pages runs through `python3 -m build_tools.build` then an audit gate (Run 11.x audit script, to be added) before being declared complete.
