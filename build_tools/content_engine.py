"""
content_engine.py — central registry mapping PID → page content.

Per LESSON 6: content is mapped to PID explicitly with assertions. Never
relies on iteration order or list indexing. Every content module declares
PAGE_CONTENT = {PID: {...}, ...} and registers via register_module().

Content shape varies by page type but always carries `meta_description`
plus an extractable lede. See content_shape.py for type-by-type schemas.
"""

import importlib
from collections import Counter


_REGISTRY = {}              # PID → content dict
_LOADED_MODULES = []        # dotted paths in load order
_DUPLICATE_FAQS = Counter() # (q_lowercase, a_excerpt) → count, for cross-page check


def register(pid, content):
    """Register content for a single PID. Asserts not already registered and shape minimum."""
    if pid in _REGISTRY:
        raise AssertionError(f"Duplicate content registration for PID '{pid}'")
    _validate_shape(pid, content)
    _track_faqs(pid, content)
    _REGISTRY[pid] = content


def register_module(dotted_path):
    """Import a content module and register its PAGE_CONTENT dict.

    Example:  register_module("content.cm_punjab")
    The module must define a top-level dict named PAGE_CONTENT.
    """
    mod = importlib.import_module(dotted_path)
    if not hasattr(mod, "PAGE_CONTENT"):
        raise AssertionError(
            f"Content module '{dotted_path}' has no PAGE_CONTENT dict"
        )
    page_content = mod.PAGE_CONTENT
    if not isinstance(page_content, dict):
        raise AssertionError(
            f"Content module '{dotted_path}' PAGE_CONTENT is not a dict"
        )
    for pid, content in page_content.items():
        register(pid, content)
    _LOADED_MODULES.append(dotted_path)


def get_content(pid):
    """Fetch content for a PID. Hard fail if missing."""
    if pid not in _REGISTRY:
        raise KeyError(
            f"No content registered for PID '{pid}'. "
            f"Load the relevant content module before rendering."
        )
    return _REGISTRY[pid]


def has_content(pid):
    return pid in _REGISTRY


def loaded_pids():
    return list(_REGISTRY.keys())


def loaded_modules():
    return list(_LOADED_MODULES)


def reset():
    """Clear the registry — useful in tests."""
    _REGISTRY.clear()
    _LOADED_MODULES.clear()
    _DUPLICATE_FAQS.clear()


# ============================================================================
# Shape validation — catches obvious mistakes at registration time
# ============================================================================
_REQUIRED_BY_TYPE = {
    "evergreen": {"meta_description", "intro"},
    "telecom":   {"meta_description", "intro"},
    "calc":      {"meta_description", "calc_config"},
    "pbn":       {"meta_description", "intro"},
    "home":      {"meta_description"},
    "404":       {},
}


def _validate_shape(pid, content):
    if not isinstance(content, dict):
        raise AssertionError(f"PID '{pid}': content must be a dict")
    # We don't know the page type here without PAGES — that's enforced at render time.
    # But check that we have *something* useful.
    if "meta_description" not in content:
        raise AssertionError(f"PID '{pid}': missing 'meta_description'")
    md = content["meta_description"]
    if not (50 <= len(md) <= 200):
        raise AssertionError(
            f"PID '{pid}': meta_description must be 50-200 chars (got {len(md)})"
        )


def _track_faqs(pid, content):
    """Track FAQ q+a pairs to flag cross-page duplicates (LESSON 2)."""
    faq = content.get("faq")
    if not faq:
        return
    for it in faq:
        q = (it.get("q") or "").strip().lower()
        a = (it.get("a") or "").strip()
        # Use first 80 chars of answer as a fingerprint
        a_fp = a[:80].lower()
        if q and a_fp:
            _DUPLICATE_FAQS[(q, a_fp)] += 1


def cross_page_duplicate_faqs():
    """Return any FAQ (q, a_excerpt) pairs that appear on more than 2 pages."""
    return {k: v for k, v in _DUPLICATE_FAQS.items() if v > 2}


def validate_against_pages(PAGES):
    """Check that every registered content has a matching page in PAGES.
    Returns (missing_in_PAGES, missing_in_content) tuples."""
    pages_set = set(PAGES.keys())
    registered = set(_REGISTRY.keys())
    extra_in_content = registered - pages_set
    missing_in_content = pages_set - registered
    return sorted(extra_in_content), sorted(missing_in_content)
