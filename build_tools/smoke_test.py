"""
smoke_test.py — end-to-end pipeline verification.

Registers stub content for one page per type (home, evergreen, calc, pbn, 404),
runs the build, writes HTML to dist/, and prints what was generated.

This is NOT production content. It exists to:
  1. Catch template syntax errors before we write the real content
  2. Let M open the HTML in a browser to verify Newsroom Wire visually
  3. Confirm schema generators don't emit forbidden types

Run:  python3 -m build_tools.smoke_test
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from build_tools.content_engine import register, reset
from build_tools.build import build_all


def install_stub_content():
    """Register one stub per page type. PIDs chosen for variety."""
    reset()

    # ------- HOME --------
    register("HOME", {
        "meta_description": "Official methods vs unofficial shortcuts for BISP, NADRA, FBR, vehicle, electricity, gas — every Pakistani civic service, verified.",
        "hero": {
            "tag": "The Pakistani Civic Wire",
            "headline": "Know the Official Way",
            "lede": "Agents charge for free government services. Phishing texts pretend to be 8171. WhatsApp groups spread fake forms. Every page on this site separates what's verified from what's a shortcut you'll regret.",
            "cta_label": "Browse Sections",
            "cta_url": "#sections",
        },
        "categories_h2": "Browse by Section",
        "categories_intro": "<p>Fifteen sections. Two-hundred-ninety-four pages. Each page has one job: tell you the official portal, then expose the unofficial shortcuts so you don't fall for them.</p>",
        "category_cards": [
            {"kicker": "Identity",      "title": "NADRA & CNIC",        "url": "/new-cnic-apply-documents/",         "desc": "New CNIC, renewal, B-Form, NICOP, address change. Pak Identity portal walkthroughs and the agent traps to avoid.", "count": 15},
            {"kicker": "Federal Welfare","title": "BISP / Ehsaas",      "url": "/bisp-eligibility-check-8171/",      "desc": "8171 portal and SMS service. Eligibility check, payment status, Kafalat registration — without paying anyone.", "count": 15},
            {"kicker": "Utility Bills", "title": "Electricity & WAPDA", "url": "/lesco-bill-online-check/",          "desc": "LESCO, MEPCO, IESCO, K-Electric — bill check, duplicate bill, new connection, complaint filing.", "count": 25},
            {"kicker": "Travel Docs",   "title": "Passport",            "url": "/passport-renewal-online-pakistan/", "desc": "DGIP portal renewal, e-passport, child passport, fast track vs urgent — and what RPO collection actually involves.", "count": 13},
            {"kicker": "DLIMS",         "title": "Driving License",     "url": "/driving-license-apply-online-punjab/", "desc": "Learner, regular, international license. DLIMS portal, test prep, document checklist, e-license download.", "count": 15},
            {"kicker": "Tools",         "title": "Calculators",         "url": "/electricity-bill-calculator/",      "desc": "Income tax, PTA tax, zakat, electricity bill, EMI, solar savings, marla conversions — all browser-side, no signups.", "count": 40},
        ],
        "trust_h2": "How We Verify",
        "trust_section": "<p>Every official portal URL is checked against the issuing department's primary domain. Every unofficial pattern listed is one we've seen in reader reports — but we never publish specific phone numbers or name real people. The point is to recognize the pattern, not to chase the operator. When a portal changes (FBR moved IRIS in 2024; NADRA renamed e-Sahulat in 2023), we update the page.</p>",
        "faq": [
            {"q": "Is everything on this site really free?",
             "a": "Every page describes the official government method, which is either free or has a fixed government fee. If the page mentions a service that costs Rs. 100, that's the actual NADRA/FBR/Excise fee — not our fee. We do not sell services."},
            {"q": "Why a separate section for 'unofficial methods'?",
             "a": "Because the agents and middlemen exist whether we acknowledge them or not. Pretending they don't makes readers more vulnerable, not less. We describe the patterns — 'agent charges Rs. 2,000 for a free service' — without naming specific operators."},
            {"q": "How often do you update pages?",
             "a": "When a portal URL changes, when fee structures shift in the federal or provincial budget, and when reader reports surface new scam patterns. Each page shows the last verification date at the top."},
        ],
    })

    # ------- EVERGREEN (use B1 — BISP eligibility check, real PID) --------
    register("B1", {
        "meta_description": "Check BISP eligibility through the official 8171 web portal in under two minutes. CNIC entry, captcha, instant result — and the agent scams to ignore.",
        "kicker": "Federal Welfare · Eligibility Check",
        "lede": "The 8171 portal is free. If anyone is charging you, they are pocketing the money.",
        "intro": "<p>BISP eligibility is the first step before any payment, Kafalat registration, or Taleemi Wazaif claim. The check itself takes under two minutes through the official 8171 web portal. You enter your CNIC, solve a captcha, and the system either confirms eligibility or tells you to update your survey data. Nothing else is required at this stage — no fee, no agent, no document upload.</p>",
        "official": {
            "label": "Official Method",
            "body_html": (
                "<p>The verified portal is <strong>8171.bisp.gov.pk</strong>. The check is also available by SMS — type your CNIC (without dashes) and send to <strong>8171</strong>. Both routes are free and operated directly by the Benazir Income Support Programme. The web portal returns the result instantly; SMS replies usually arrive within a few minutes.</p>"
                "<p>You need only your 13-digit CNIC. If the result says you are eligible, you can proceed to nearest BISP Tehsil office for biometric verification.</p>"
            ),
        },
        "unofficial": {
            "label": "Unofficial Methods People Try",
            "items": [
                {"claim": "An agent at the nearest mobile shop offers to check eligibility for Rs. 500.",
                 "reality": "Eligibility check is free on 8171.bisp.gov.pk and free by SMS to 8171. The Rs. 500 buys you nothing the portal won't show you in two minutes."},
                {"claim": "A WhatsApp message says you've been approved and just need to click a link to claim Rs. 25,000.",
                 "reality": "BISP does not send approval messages with claim links. The link is a phishing site that harvests your CNIC and one-time password to drain your linked mobile wallet."},
                {"claim": "A 'consultant' near the kacheri promises to fix ineligibility for Rs. 3,000.",
                 "reality": "Ineligibility is fixed by re-doing the household survey through your local BISP office — also free. Nobody can override the eligibility algorithm for a payment."},
            ],
        },
        "why_official_safer": "<p>The unofficial routes share one trait: they ask for your CNIC and often your mobile-wallet PIN. Once those leave your hands, you have no recovery path. The official portal asks only for your CNIC, and the result is read-only — no money moves, no PIN is exchanged. Reports to BISP's complaint cell are also tied to your verified CNIC, so if something goes wrong on the official path, there is a trail.</p>",
        "full_guide_h2": "How to Check BISP Eligibility — The Official Way",
        "full_guide": [
            {"h3": "Step 1: Open 8171.bisp.gov.pk in a browser",
             "body_html": "<p>Use any browser on phone or desktop. Confirm the URL — the genuine portal ends in <code>.gov.pk</code>. Sites ending in .com, .pk, or .net that claim to be BISP are not the official portal regardless of how official the design looks.</p>"},
            {"h3": "Step 2: Enter your 13-digit CNIC without dashes",
             "body_html": "<p>The CNIC field accepts only digits. If the system says CNIC not found, double-check for transposed digits — this is the most common cause of false negatives.</p>"},
            {"h3": "Step 3: Solve the captcha",
             "body_html": "<p>The captcha is case-sensitive. If it fails twice, refresh the page and try again rather than reloading the captcha repeatedly.</p>"},
            {"h3": "Step 4: Read the result carefully",
             "body_html": "<p>The portal returns one of three messages: eligible, ineligible, or 'survey pending'. Eligible means you can proceed to a BISP Tehsil office for biometric verification. Ineligible means your household survey scores you above the cutoff — you can request a re-survey. Survey pending means BISP hasn't visited your household yet; nothing to do but wait or visit a registration centre.</p>"},
        ],
        "supporting": {
            "type": "table",
            "h2": "What Each Eligibility Result Means",
            "headers": ["Result", "Meaning", "What to do next"],
            "rows": [
                ["Eligible",        "Household qualifies for BISP support based on the latest survey", "Visit nearest BISP Tehsil office with original CNIC for biometric verification"],
                ["Ineligible",      "Household scored above the poverty cutoff in the survey",         "Request a re-survey at the BISP office if your circumstances have changed"],
                ["Survey pending",  "BISP has not yet completed your household's poverty score survey", "Wait for the survey team or visit a registration centre to schedule one"],
                ["CNIC not found",  "The CNIC is not in BISP's database",                              "Verify the CNIC is correct; if so, register via the new-registration flow"],
            ],
        },
        "faq": [
            {"q": "Does the 8171 portal work for both BISP and Ehsaas Kafalat?",
             "a": "Yes. Ehsaas Kafalat is the cash-transfer programme operated under BISP, so the same portal and CNIC check applies. Taleemi Wazaif (the education stipend) uses the same eligibility but adds school-enrolment verification at the next step."},
            {"q": "Can I check eligibility on someone else's behalf?",
             "a": "Technically yes — the portal accepts any CNIC — but you should not. Sharing someone's CNIC with anyone outside the immediate household opens the door to wallet fraud. Encourage family members to check their own CNIC on a trusted device."},
            {"q": "What if I do not have internet access for the web portal?",
             "a": "SMS your 13-digit CNIC without dashes to 8171. The reply comes from the same database. Standard SMS rates apply on your network; BISP does not charge a fee."},
            {"q": "Why does the SMS reply take so long sometimes?",
             "a": "Volume. 8171 handles millions of requests around payment cycles, and replies get queued. If you have not received a reply within 24 hours, resend once. Multiple resends within minutes push your request to the back of the queue."},
        ],
    })

    # ------- CALCULATOR (use N17 — Zakat) --------
    register("N17", {
        "meta_description": "Calculate zakat in Pakistan with the official nisab values. Cash, gold, silver, stocks, business assets — all in one place, browser-side, no signup.",
        "kicker": "Calculator",
        "lede": "Enter what you hold above the nisab threshold. The math runs in your browser; nothing is sent or stored.",
        "intro": "<p>Zakat is 2.5% of qualifying wealth held for one lunar year above the nisab threshold. The calculator below uses the State Bank's annually-announced nisab for cash, plus reference values for gold and silver. The result is yours to verify — we do not store your inputs and we do not collect zakat.</p>",
        "calc_config": {
            "title": "Zakat Calculator (2.5%)",
            "fields": [
                {"id": "cash",      "label": "Cash on hand and in bank (Rs.)",     "type": "number", "min": 0, "default": 0,   "help": "Include savings accounts, current accounts, and physical cash."},
                {"id": "gold_g",    "label": "Gold weight (grams)",                "type": "number", "min": 0, "default": 0,   "help": "Total weight regardless of karat — adjusted in the rate."},
                {"id": "gold_rate", "label": "Current gold rate per gram (Rs.)",   "type": "number", "min": 0, "default": 28500,"help": "Today's 24K rate per gram from SBP or a major bullion source."},
                {"id": "silver_g",  "label": "Silver weight (grams)",              "type": "number", "min": 0, "default": 0},
                {"id": "silver_rate","label": "Current silver rate per gram (Rs.)","type": "number", "min": 0, "default": 320},
                {"id": "stocks",    "label": "Market value of investment stocks (Rs.)", "type": "number", "min": 0, "default": 0, "help": "Tradeable shares held for investment. Long-term holdings have different scholarly opinions."},
                {"id": "business",  "label": "Net business assets (Rs.)",          "type": "number", "min": 0, "default": 0,   "help": "Inventory + receivables − short-term liabilities."},
                {"id": "debts",     "label": "Short-term debts you owe (Rs.)",     "type": "number", "min": 0, "default": 0},
            ],
            "button_label": "Calculate Zakat",
            "result_label": "Zakat Due (2.5%)",
        },
        "explainer": "<p>The calculator sums your zakatable assets, subtracts short-term debts, and applies 2.5% if the result exceeds the nisab threshold. The nisab is the lower of the gold-equivalent (87.48g) and silver-equivalent (612.36g) values. The silver nisab is almost always the binding constraint and is what most madrasas use as the default.</p><p>This tool covers the most common assets. For agricultural produce (ushr), livestock zakat, and the rikaz on found treasure, the rates differ — consult a scholar for those cases.</p>",
        "official": {
            "label": "Official Reference",
            "body_html": "<p>The State Bank of Pakistan publishes the cash nisab value annually before Ramadan. You can find it on <strong>sbp.org.pk</strong> under public notices. Banks deduct zakat automatically on profit-bearing accounts unless you file a CZ-50 zakat-declaration form at the start of the zakat year.</p>",
        },
        "unofficial": {
            "label": "Common Misconceptions",
            "items": [
                {"claim": "I'll just pay 2.5% of my salary as zakat.",
                 "reality": "Zakat is on wealth held for a lunar year, not on income. If you spend your salary as it comes in, only what remains at the end of the year is zakatable."},
                {"claim": "Gold jewellery worn regularly doesn't count.",
                 "reality": "There are two scholarly positions. The majority (Hanafi included) hold that all gold beyond the nisab is zakatable, worn or not. Some scholars exempt regularly-worn jewellery. Pick the position you follow and apply it consistently."},
            ],
        },
        "faq": [
            {"q": "When does my zakat year start?",
             "a": "Your zakat year (hawl) starts the day your wealth first crossed the nisab. From that date, you measure forward one lunar year (354 days), then calculate zakat on whatever you hold on that anniversary."},
            {"q": "Do I add or subtract a home loan from my zakatable wealth?",
             "a": "Long-term debts like a 20-year mortgage are not deducted in the standard view — only the current year's instalments would be. Otherwise, every mortgaged household would owe no zakat, which contradicts the principle."},
            {"q": "My bank already deducts zakat. Do I owe more?",
             "a": "Bank deduction covers only the balance in your profit-bearing account on the 1st of Ramadan. Gold, silver, stocks, business assets, and accounts held in CZ-50 declared status are not covered. You owe zakat on those separately."},
        ],
    })

    # ------- PBN (P1 — Pillarstone, generic anchor) --------
    register("P1", {
        "meta_description": "Real construction costs for a 3 marla house in DHA Lahore — material rates, labour, finishing, and the bracketing that separates Phase 5 from Phase 9.",
        "kicker": "Editorial · Construction",
        "lede": "Phase matters more than the marla number. A 3 marla in Phase 9 Prism is not the same build as a 3 marla in Phase 5.",
        "intro": "<p>If you ask three contractors what a 3 marla house costs to build in DHA Lahore, you'll get three different numbers — and all three may be honest. The number depends on phase, finish tier, structural choices (basement, slab thickness, plot orientation), and the month you start. This piece breaks the math into the brackets most owners actually face in 2026.</p>",
        "body_sections": [
            {"h2": "What 3 marla actually means in DHA",
             "body_html": "<p>3 marla in DHA is 675 square feet of plot. The typical build covers ground floor plus first floor plus a small mumty, giving roughly 1,300 to 1,500 square feet of covered area depending on setbacks. Phase 5 plots usually have stricter side-setback rules than Phase 9, which changes the usable footprint by 30–50 square feet on each floor.</p>"},
            {"h2": "The grey-structure bracket",
             "body_html": "<p>Grey structure — foundation, columns, slab, walls, roof, basic plumbing and electrical conduits — runs Rs. 2,200 to Rs. 2,900 per square foot in early 2026. Rebar grade and cement type drive most of the variance. Mughal bars vs Ittefaq vs Amreli, OPC vs SRC cement — these are not interchangeable line items, even if a contractor's BOQ groups them as 'standard'.</p>"},
            {"h2": "Where finishing budgets quietly double",
             "body_html": "<p>Finishing is where the 'I told you so' moments live. Imported tiles vs Master vs Shabbir, solid wood vs MDF veneer for doors, electrical fittings from Schneider vs Pak-branded — each of these has a 2x to 3x spread. A 3 marla finish on a low budget lands at Rs. 1,400 per square foot; on a mid-range budget Rs. 2,200; on premium Rs. 3,500-plus. The middle bracket is where most owners end up by month four of construction once the original 'standard' choices reveal themselves as unlivable.</p>"},
            {"h2": "Cost estimation tools and where they fall short",
             "body_html": "<p>Generic online calculators give a single per-square-foot number multiplied by area. That works for a rough ceiling but misses the phase-specific rules and the finishing spread. For a DHA-specific breakdown that factors in current cement, rebar, and labour rates, you can {anchor_html} from a contractor familiar with each phase's bylaws.</p>",
             "contains_backlink": True},
            {"h2": "The line items most owners forget",
             "body_html": "<p>Boundary wall plaster on the outer face. Underground water tank waterproofing. Generator pad and ATS panel. UPS room. Servant toilet rough-in. Sui gas internal piping. Internet conduits to each room (because nobody wants to chase Cat6 through a finished wall later). Each of these is small individually but together they add 8–12% to a budget that didn't include them.</p>"},
        ],
        "faq": [
            {"q": "Is it cheaper to buy a constructed 3 marla or build from scratch?",
             "a": "In Phase 5 and Phase 6 the constructed-house premium has compressed since 2024 — building yourself saves maybe 8-12% if you can absorb the 14-18 month timeline and supervise weekly. In Phase 8 and Phase 9 where stock is newer, the premium is wider and self-build saves more."},
            {"q": "How much should I keep as buffer beyond the BOQ?",
             "a": "15-20% on top of the BOQ total. Cement and rebar move quarterly; finishing-tier upgrades almost always happen mid-build; and DHA inspection corrections add a long tail of small charges."},
        ],
    })

    # ------- 404 --------
    register("P404", {
        "meta_description": "This page is no longer available. Browse the main sections of europeanunion.pk or use the menu to find what you need.",
        "headline": "We Couldn't Find That Page",
        "lede": "The URL may have changed, or the page may have been merged into a larger guide. Try one of the suggested links below.",
        "body_html": "<p>If you got here from an external link, the page may have been retired or renamed when we restructured the section. The internal search and the top navigation will get you to the current version.</p>",
        "suggested_links": [
            {"label": "Homepage",                "url": "/"},
            {"label": "Check BISP Eligibility",  "url": "/bisp-eligibility-check-8171/"},
            {"label": "Check LESCO Bill",        "url": "/lesco-bill-online-check/"},
            {"label": "Renew Passport",          "url": "/passport-renewal-online-pakistan/"},
            {"label": "Income Tax Calculator",   "url": "/income-tax-calculator/"},
        ],
    })


if __name__ == "__main__":
    install_stub_content()
    ok = build_all(strict=False, verbose=True)
    sys.exit(0 if ok else 1)
