"""
validate.py — Foundation sanity checks.
Runs before any content batch. Catches the LESSON 6 mistake early
(PID→H1 mapping integrity).
"""

import sys
from collections import Counter

from config import PAGES, NAV, SITE, CATEGORIES, VOICE, CONTENT_DNA

errors = []
warns = []


def err(msg):
    errors.append(msg)


def warn(msg):
    warns.append(msg)


# ============================================================================
# Check 1: PID uniqueness (dict keys, automatically unique, but assert anyway)
# ============================================================================
pids = list(PAGES.keys())
if len(pids) != len(set(pids)):
    err(f"Duplicate PIDs detected: {[p for p, c in Counter(pids).items() if c > 1]}")

# ============================================================================
# Check 2: Slug uniqueness
# ============================================================================
slugs = [p["slug"] for p in PAGES.values()]
dup_slugs = [s for s, c in Counter(slugs).items() if c > 1]
if dup_slugs:
    err(f"Duplicate slugs: {dup_slugs}")

# ============================================================================
# Check 3: H1 uniqueness (case-insensitive)
# ============================================================================
h1s = [p["h1"].strip().lower() for p in PAGES.values()]
dup_h1 = [h for h, c in Counter(h1s).items() if c > 1]
if dup_h1:
    err(f"Duplicate H1s: {dup_h1}")

# ============================================================================
# Check 4: Slug format — must start AND end with /, except 404
# ============================================================================
for pid, p in PAGES.items():
    slug = p["slug"]
    if pid == "P404":
        continue
    if not slug.startswith("/"):
        err(f"{pid}: slug doesn't start with /  →  {slug}")
    if not slug.endswith("/"):
        err(f"{pid}: slug doesn't end with /  →  {slug}")
    if ".html" in slug and pid != "P404":
        err(f"{pid}: slug contains .html  →  {slug}")
    if " " in slug:
        err(f"{pid}: slug contains space  →  {slug}")

# ============================================================================
# Check 5: Required keys per type
# ============================================================================
for pid, p in PAGES.items():
    for k in ("slug", "h1", "category", "type"):
        if k not in p:
            err(f"{pid}: missing required key '{k}'")
    if p["type"] == "calc" and "calc_id" not in p:
        err(f"{pid}: calc page missing calc_id")
    if p["type"] == "pbn":
        for k in ("anchor", "target", "link_type"):
            if k not in p:
                err(f"{pid}: PBN page missing '{k}'")

# ============================================================================
# Check 6: PBN backlinks — anchor uniqueness within same target domain group
# (different anchors per article are required per Section 5)
# ============================================================================
pbn_anchors = [(p["anchor"], p["target"]) for p in PAGES.values() if p["type"] == "pbn"]
seen = set()
for a, t in pbn_anchors:
    key = (a.lower(), t)
    if key in seen:
        warn(f"PBN anchor+target collision: {a} → {t}")
    seen.add(key)

# Check anchor types: each target domain should have a mix of generic + branded
from urllib.parse import urlparse

domain_link_types = {}
for pid, p in PAGES.items():
    if p["type"] != "pbn":
        continue
    domain = urlparse(p["target"]).netloc.replace("www.", "")
    domain_link_types.setdefault(domain, []).append(p["link_type"])

for domain, types in domain_link_types.items():
    if len(set(types)) < 2:
        warn(f"Domain {domain} has only {set(types)} backlinks — should mix generic + branded")

# ============================================================================
# Check 7: Categories all exist in CATEGORIES dict
# ============================================================================
for pid, p in PAGES.items():
    if p["category"] not in CATEGORIES:
        err(f"{pid}: unknown category '{p['category']}'")

# ============================================================================
# Check 8: NAV links all resolve to a real page slug
# ============================================================================
all_slugs = set(slugs)
for item in NAV:
    if item["url"] and item["url"] not in all_slugs and item["url"] != "/":
        err(f"NAV top-level link doesn't exist: {item['label']} → {item['url']}")
    for child in item.get("children", []):
        if child["url"] not in all_slugs:
            err(f"NAV child link doesn't exist: {child['label']} → {child['url']}")

# ============================================================================
# Check 9: SITE base_url has no trailing slash, has https://
# ============================================================================
if not SITE["base_url"].startswith("https://"):
    err(f"SITE.base_url not https: {SITE['base_url']}")
if SITE["base_url"].endswith("/"):
    err(f"SITE.base_url has trailing slash: {SITE['base_url']}")

# ============================================================================
# Check 10: Page counts vs SITE declaration
# ============================================================================
declared = SITE["total_pages"]
actual = len(PAGES)
if declared != actual:
    err(f"SITE.total_pages={declared} but PAGES has {actual} entries")

# ============================================================================
# Check 11: VOICE & CONTENT_DNA basic structure
# ============================================================================
required_voice = ("persona_short", "persona_full", "banned_phrases", "register_rules")
for k in required_voice:
    if k not in VOICE:
        err(f"VOICE missing '{k}'")
if not VOICE["banned_phrases"]:
    err("VOICE.banned_phrases is empty")

required_dna = ("id", "name", "sections", "css_classes")
for k in required_dna:
    if k not in CONTENT_DNA:
        err(f"CONTENT_DNA missing '{k}'")

# ============================================================================
# REPORT
# ============================================================================
type_counts = Counter(p["type"] for p in PAGES.values())
cat_counts = Counter(p["category"] for p in PAGES.values())

print("=" * 68)
print(f" europeanunion.pk — Foundation Validator")
print("=" * 68)
print(f"  Site:           {SITE['name']}")
print(f"  Domain:         {SITE['domain']}")
print(f"  Design:         {SITE['design_name']}")
print(f"  Content DNA:    {SITE['content_dna_name']}")
print(f"  Total pages:    {len(PAGES)}")
print()
print("  Pages by type:")
for t, c in sorted(type_counts.items()):
    print(f"    {t:12} {c:>4}")
print()
print("  Pages by category:")
for c, n in sorted(cat_counts.items()):
    print(f"    {c:14} {n:>4}  ({CATEGORIES[c]['label']})")
print()
print(f"  NAV top-level items:  {len(NAV)}")
print(f"  Banned phrases:       {len(VOICE['banned_phrases'])}")
print(f"  DNA sections:         {len(CONTENT_DNA['sections'])}")
print()

if warns:
    print("WARNINGS:")
    for w in warns:
        print(f"  ⚠️  {w}")
    print()

if errors:
    print("ERRORS:")
    for e in errors:
        print(f"  ❌ {e}")
    print()
    print(f"FAIL — {len(errors)} error(s)")
    sys.exit(1)

print("=" * 68)
print(f"  ✅ FOUNDATION OK — {len(PAGES)} pages, 0 errors, {len(warns)} warnings")
print("=" * 68)
