"""
europeanunion.pk — Site 15 of 16
Foundation config: SITE, VOICE, CONTENT_DNA, NAV, PAGES.
No page CONTENT lives here — only metadata (slug, h1, category, type, PBN target).

Content DNA: Official vs Unofficial
Design: Newsroom Wire
"""

# ============================================================================
# SITE
# ============================================================================
SITE = {
    # Identity
    "name": "European Union PK",
    "domain": "europeanunion.pk",
    "base_url": "https://www.europeanunion.pk",
    "tagline": "Official Methods vs Shortcuts — Know the Difference",
    "masthead_kicker": "The Pakistani Civic Wire",  # newspaper-style dateline
    "language": "en",
    "locale": "en_PK",

    # Content DNA
    "content_dna_id": "official-unofficial",
    "content_dna_name": "Official vs Unofficial",

    # Visual identity
    "design_name": "Newsroom Wire",
    "primary_typeface": "Roboto Slab",
    "body_typeface": "Source Sans 3",
    "mono_typeface": "JetBrains Mono",

    # Network
    "site_number": 15,
    "network_size": 16,

    # Editorial conventions
    "publisher_name": "European Union PK Editorial Desk",
    "verification_label": "Last verified",
    "build_date": "2026-06-03",

    # SEO
    "default_og_image": "/og-default.png",
    "twitter_card_type": "summary_large_image",
    "twitter_handle": None,

    # Totals (source of truth — see PAGES below)
    "total_pages": 294,  # 1 home + 1 404 + 18 telecom + 250 evergreen + 24 PBN
}

# ============================================================================
# VOICE — investigative consumer journalist persona
# ============================================================================
VOICE = {
    "persona_short": (
        "Investigative consumer journalist on a watchdog beat covering "
        "Pakistani public services. Knows the official portal and knows "
        "every scam pattern that surrounds it."
    ),
    "persona_full": (
        "Writes like someone who has personally caught agents charging "
        "Rs. 2,000 for a free government service. Always separates the "
        "verified official method from the rumored / agent / WhatsApp "
        "version. Tone is protective and slightly angry about exploitation: "
        "'The official portal is free. If someone is charging you, they're "
        "pocketing the money.' Uses Pakistani English naturally — Rs., "
        "CNIC, challan, load, kacheri. Names scam PATTERNS, never real "
        "phone numbers or real people. Occasionally calls out specific "
        "patterns: 'That SMS saying your BISP payment is ready? It's a "
        "phishing link. The real portal is 8171.bisp.gov.pk.'"
    ),

    # Hard-banned register markers
    "banned_phrases": [
        "in today's fast-paced world", "when it comes to", "look no further",
        "nestled in", "boasts", "delve into", "navigate the complexities",
        "in conclusion", "harness the power", "unlock the potential",
        "game-changer", "cutting-edge", "state-of-the-art", "comprehensive guide",
        "without further ado", "as a matter of fact", "rest assured",
        "in our experience", "according to our team", "we strongly recommend",
        "at the end of the day", "the bottom line", "needless to say",
    ],

    # Editorial rules
    "register_rules": [
        "Vary sentence length aggressively — burstiness is mandatory",
        "No template pools for body text — each paragraph written for THIS page",
        "No quota'd 'according to' / 'in our experience' phrasing",
        "No FAQ answer reused on >2 pages (LESSON 2)",
        "Each body paragraph >150 chars must be unique across the site (LESSON 1)",
        "H2 wording must vary per page even where DNA structure repeats (LESSON 4)",
        "Unofficial methods callouts must be SPECIFIC scam patterns, not generic 'beware of scams'",
        "Never name real phone numbers, real agents, or real people — describe patterns",
        "Use Pakistani English vocabulary where it lands naturally",
    ],

    "pakistani_english_vocab": [
        "Rs.", "CNIC", "B-Form", "NICOP", "challan", "load", "easyload",
        "MOFA", "DHA", "DHA Lahore", "kacheri", "tehsil", "patwari",
        "lambardar", "kanal", "marla", "purcha", "fard", "shajra-e-nasab",
        "intiqal", "WAPDA", "DISCO", "Sui gas", "Suzuki", "rikshaw",
        "rickshaw", "jugaad", "parchi", "Naib Tehsildar", "FBR",
    ],
}

# ============================================================================
# CONTENT DNA — the page structure (this IS the article, not a header widget)
# ============================================================================
CONTENT_DNA = {
    "id": "official-unofficial",
    "name": "Official vs Unofficial",

    # Section ORDER for every regular article. The DNA IS the page structure
    # (LESSON 5 — not a bolted-on widget).
    "sections": [
        "intro_definitional",       # 80–120 words; extractable first sentence
        "official_method_box",      # ✅ box: verified portal/code/office
        "unofficial_methods_box",   # ⚠️ box: 2–4 specific scam patterns exposed
        "why_official_safer",       # paragraph: concrete consequences of unofficial
        "full_official_guide",      # step-by-step walkthrough of the correct way
        "supporting_detail",        # tables, fees, eligibility, edge cases
        "faq",                      # 4–6 questions, all topic-specific
    ],

    # HTML class hooks (matched in style.css)
    "css_classes": {
        "official_box":         "official-box",
        "official_label":       "official-label",
        "unofficial_box":       "unofficial-box",
        "unofficial_label":     "unofficial-label",
        "unofficial_item":      "unofficial-item",
        "claim_label":          "claim-label",
        "reality_label":        "reality-label",
        "faq_block":            "faq",
        "faq_item":             "faq-item",
        "faq_question":         "faq-q",
        "faq_answer":           "faq-a",
        "breadcrumb":           "breadcrumb",
        "package_table":        "pkg-table",
        "calc_tool":            "calc-tool",
        "verification_chip":    "verified-chip",
    },

    # Newsroom Wire visual cues
    "official_box_chip_text":   "✅ VERIFIED SOURCE",
    "unofficial_box_chip_text": "⚠️ UNVERIFIED — READER REPORTS",
}

# ============================================================================
# NAV — primary navigation (compact for mobile; hub-style for SEO crawl)
# ============================================================================
NAV = [
    {"label": "Home", "url": "/", "children": []},

    {"label": "Telecom", "url": None, "children": [
        {"label": "Jazz Call Packages",      "url": "/jazz-call-packages/"},
        {"label": "Jazz Internet Packages",  "url": "/jazz-internet-packages/"},
        {"label": "Telenor Internet",        "url": "/telenor-internet-packages/"},
        {"label": "Ufone Internet",          "url": "/ufone-internet-packages/"},
        {"label": "Zong Internet",           "url": "/zong-internet-packages/"},
        {"label": "PTCL Internet",           "url": "/ptcl-internet-packages/"},
        {"label": "Nayatel",                 "url": "/nayatel-internet-packages/"},
        {"label": "StormFibre",              "url": "/stormfibre-internet-packages/"},
    ]},

    {"label": "Schemes", "url": "/all-cm-punjab-schemes/", "children": [
        {"label": "CM Punjab Laptop Scheme",      "url": "/cm-punjab-laptop-scheme-apply-online/"},
        {"label": "Honhaar Scholarship",          "url": "/honhaar-scholarship-apply-online/"},
        {"label": "Roshan Gharana Solar",         "url": "/cm-punjab-roshan-gharana-solar-scheme/"},
        {"label": "Sehat Card Plus",              "url": "/cm-punjab-health-card-sehat-card/"},
        {"label": "BISP / Ehsaas",                "url": "/bisp-eligibility-check-8171/"},
        {"label": "All Schemes Hub",              "url": "/all-cm-punjab-schemes/"},
    ]},

    {"label": "Bills", "url": None, "children": [
        {"label": "LESCO Bill",       "url": "/lesco-bill-online-check/"},
        {"label": "MEPCO Bill",       "url": "/mepco-bill-online-check/"},
        {"label": "K-Electric Bill",  "url": "/k-electric-bill-online-check/"},
        {"label": "SNGPL Gas Bill",   "url": "/sngpl-bill-online-check/"},
        {"label": "SSGC Gas Bill",    "url": "/ssgc-bill-online-check/"},
        {"label": "WASA Water Bill",  "url": "/wasa-water-bill-online-check/"},
    ]},

    {"label": "ID & Travel", "url": None, "children": [
        {"label": "New CNIC",            "url": "/new-cnic-apply-documents/"},
        {"label": "CNIC Renewal",        "url": "/cnic-renewal-online-nadra/"},
        {"label": "B-Form",              "url": "/b-form-online-apply/"},
        {"label": "NICOP (Overseas)",    "url": "/nicop-apply-overseas-pakistanis/"},
        {"label": "Passport Renewal",    "url": "/passport-renewal-online-pakistan/"},
        {"label": "E-Passport",          "url": "/e-passport-pakistan-apply/"},
    ]},

    {"label": "Vehicles", "url": None, "children": [
        {"label": "Vehicle Verification (MTMIS)", "url": "/mtmis-vehicle-verification-punjab/"},
        {"label": "E-Challan Check",              "url": "/e-challan-check-by-cnic/"},
        {"label": "Token Tax",                    "url": "/token-tax-check-online-punjab/"},
        {"label": "Driving License (DLIMS)",      "url": "/driving-license-apply-online-punjab/"},
        {"label": "Learner License",              "url": "/learner-driving-license-apply/"},
        {"label": "International Driving License","url": "/international-driving-license-pakistan/"},
    ]},

    {"label": "Money & Tax", "url": None, "children": [
        {"label": "File Income Tax Return", "url": "/file-income-tax-return-online/"},
        {"label": "Become Filer",           "url": "/how-to-become-tax-filer/"},
        {"label": "FBR ATL Check",          "url": "/fbr-active-taxpayer-list-check/"},
        {"label": "JazzCash",               "url": "/open-jazzcash-account/"},
        {"label": "Easypaisa",              "url": "/open-easypaisa-account/"},
        {"label": "RAAST Transfers",        "url": "/raast-instant-transfer/"},
    ]},

    {"label": "Solar & PTA", "url": None, "children": [
        {"label": "Net Metering Apply",     "url": "/net-metering-apply-pakistan/"},
        {"label": "Solar Subsidy Punjab",   "url": "/solar-panel-subsidy-punjab/"},
        {"label": "How Many Panels?",       "url": "/how-many-solar-panels-needed/"},
        {"label": "Register Phone PTA",     "url": "/register-phone-pta-dirbs/"},
        {"label": "Pay PTA Tax",            "url": "/pay-pta-tax-online/"},
        {"label": "Check IMEI",             "url": "/how-to-check-imei-number/"},
    ]},

    {"label": "Housing", "url": None, "children": [
        {"label": "Naya Pakistan Housing", "url": "/naya-pakistan-housing-scheme-apply/"},
        {"label": "Apni Chhat Apna Ghar",  "url": "/apni-chhat-apna-ghar-scheme/"},
        {"label": "Land Record (PLRA)",    "url": "/land-record-online-punjab/"},
        {"label": "Property Fard",         "url": "/property-fard-online-check/"},
        {"label": "Verify Before Buying",  "url": "/verify-property-before-buying/"},
    ]},

    {"label": "Calculators", "url": "/electricity-bill-calculator/", "children": [
        {"label": "Electricity Bill",  "url": "/electricity-bill-calculator/"},
        {"label": "Income Tax",        "url": "/income-tax-calculator/"},
        {"label": "PTA Tax",           "url": "/pta-tax-calculator/"},
        {"label": "Zakat",             "url": "/zakat-calculator/"},
        {"label": "Solar Savings",     "url": "/solar-savings-calculator/"},
        {"label": "Loan EMI",          "url": "/loan-emi-calculator/"},
        {"label": "Sqft → Marla",      "url": "/sqft-to-marla-converter/"},
    ]},

    {"label": "Articles", "url": None, "children": [
        {"label": "DHA Construction Costs",        "url": "/3-marla-house-construction-cost-dha-lahore/"},
        {"label": "Phone Accessories",             "url": "/phone-overheats-new-battery-fix/"},
        {"label": "Contact Lenses & Eye Health",   "url": "/monthly-vs-daily-colored-contact-lenses-value/"},
        {"label": "Perfumes & Pakistani Weather",  "url": "/store-perfumes-properly-hot-pakistani-weather/"},
        {"label": "Pet Care",                      "url": "/ingredients-look-avoid-cat-food-pakistan/"},
        {"label": "Business Software",             "url": "/erp-software-helps-pakistani-exporters-compliance/"},
    ]},
]

# ============================================================================
# PAGES — single source of truth for all 294 pages
# Helper builds page dicts. PID is the dict key.
# ============================================================================
def _p(slug, h1, category, ptype, **extra):
    """Build a page entry. slug must end with '/'. ptype in {home,404,telecom,evergreen,calc,pbn}."""
    d = {"slug": slug, "h1": h1, "category": category, "type": ptype}
    d.update(extra)
    return d


PAGES = {

    # ---- HOMEPAGE + UTILITY (2) -----------------------------------------
    "HOME": _p("/", "European Union PK — Know the Official Way", "home", "home"),
    "P404": _p("/404.html", "Page Not Found", "utility", "404"),

    # ---- TELECOM PACKAGE PAGES (18) -------------------------------------
    "T1":  _p("/jazz-call-packages/",       "Jazz Call Packages — Official Activation Codes",       "telecom", "telecom", carrier="Jazz",       service="call"),
    "T2":  _p("/jazz-internet-packages/",   "Jazz Internet Packages — Verified Bundles",            "telecom", "telecom", carrier="Jazz",       service="internet"),
    "T3":  _p("/jazz-sms-packages/",        "Jazz SMS Packages — Official List",                    "telecom", "telecom", carrier="Jazz",       service="sms"),
    "T4":  _p("/telenor-call-packages/",    "Telenor Call Packages — Official Bundles",             "telecom", "telecom", carrier="Telenor",    service="call"),
    "T5":  _p("/telenor-internet-packages/","Telenor Internet Packages — Verified List",            "telecom", "telecom", carrier="Telenor",    service="internet"),
    "T6":  _p("/telenor-sms-packages/",     "Telenor SMS Packages — Official Activation",           "telecom", "telecom", carrier="Telenor",    service="sms"),
    "T7":  _p("/ufone-call-packages/",      "Ufone Call Packages — Official Codes",                 "telecom", "telecom", carrier="Ufone",      service="call"),
    "T8":  _p("/ufone-internet-packages/",  "Ufone Internet Packages — Verified Bundles",           "telecom", "telecom", carrier="Ufone",      service="internet"),
    "T9":  _p("/ufone-sms-packages/",       "Ufone SMS Packages — Official List",                   "telecom", "telecom", carrier="Ufone",      service="sms"),
    "T10": _p("/warid-call-packages/",      "Warid Call Packages — Official Activation",            "telecom", "telecom", carrier="Warid",      service="call"),
    "T11": _p("/warid-internet-packages/",  "Warid Internet Packages — Verified List",              "telecom", "telecom", carrier="Warid",      service="internet"),
    "T12": _p("/warid-sms-packages/",       "Warid SMS Packages — Official Codes",                  "telecom", "telecom", carrier="Warid",      service="sms"),
    "T13": _p("/zong-call-packages/",       "Zong Call Packages — Official Codes",                  "telecom", "telecom", carrier="Zong",       service="call"),
    "T14": _p("/zong-internet-packages/",   "Zong Internet Packages — Verified Bundles",            "telecom", "telecom", carrier="Zong",       service="internet"),
    "T15": _p("/zong-sms-packages/",        "Zong SMS Packages — Official Activation",              "telecom", "telecom", carrier="Zong",       service="sms"),
    "T16": _p("/nayatel-internet-packages/","Nayatel Internet Packages — Verified Plans",           "telecom", "telecom", carrier="Nayatel",    service="internet"),
    "T17": _p("/ptcl-internet-packages/",   "PTCL Internet Packages — Official Bundles",            "telecom", "telecom", carrier="PTCL",       service="internet"),
    "T18": _p("/stormfibre-internet-packages/","StormFibre Internet Packages — Official Triple Play","telecom", "telecom", carrier="StormFibre", service="internet"),

    # ---- CATEGORY A: CM Punjab Schemes (28) -----------------------------
    "A1":  _p("/cm-punjab-laptop-scheme-apply-online/",       "How to Apply for CM Punjab Laptop Scheme Online",   "cm-punjab", "evergreen"),
    "A2":  _p("/cm-punjab-laptop-scheme-eligibility/",        "CM Punjab Laptop Scheme Eligibility Criteria",      "cm-punjab", "evergreen"),
    "A3":  _p("/cm-punjab-laptop-scheme-merit-list/",         "How to Check CM Punjab Laptop Scheme Merit List",   "cm-punjab", "evergreen"),
    "A4":  _p("/honhaar-scholarship-apply-online/",           "How to Apply for Honhaar Scholarship Program Online","cm-punjab","evergreen"),
    "A5":  _p("/honhaar-scholarship-eligibility/",            "Honhaar Scholarship Eligibility Requirements",      "cm-punjab", "evergreen"),
    "A6":  _p("/cm-punjab-ration-card-apply/",                "How to Apply for CM Punjab Ration Card Program",    "cm-punjab", "evergreen"),
    "A7":  _p("/cm-punjab-asan-karobar-scheme/",              "How to Apply for CM Punjab Asan Karobar Scheme",    "cm-punjab", "evergreen"),
    "A8":  _p("/cm-punjab-green-tractor-program/",            "How to Apply for CM Punjab Green Tractor Program",  "cm-punjab", "evergreen"),
    "A9":  _p("/cm-punjab-e-bike-scheme/",                    "How to Apply for CM Punjab E-Bike Scheme",          "cm-punjab", "evergreen"),
    "A10": _p("/e-taxi-scheme-punjab/",                       "How to Apply for E-Taxi Scheme Punjab",             "cm-punjab", "evergreen"),
    "A11": _p("/cm-punjab-roshan-gharana-solar-scheme/",      "How to Apply for Roshan Gharana Solar Panel Scheme","cm-punjab", "evergreen"),
    "A12": _p("/cm-punjab-health-card-sehat-card/",           "How to Get CM Punjab Health Card (Sehat Card Plus)","cm-punjab", "evergreen"),
    "A13": _p("/cm-punjab-female-ambassador-program/",        "How to Apply for CM Punjab Female Ambassador Program","cm-punjab","evergreen"),
    "A14": _p("/dhee-rani-program-apply/",                    "How to Apply for Dhee Rani Program",                "cm-punjab", "evergreen"),
    "A15": _p("/cm-punjab-green-credit-program/",             "How to Apply for CM Punjab Green Credit Program",   "cm-punjab", "evergreen"),
    "A16": _p("/cm-punjab-nigahban-card/",                    "How to Apply for CM Punjab Nigahban Card",          "cm-punjab", "evergreen"),
    "A17": _p("/cm-punjab-livestock-card-scheme/",            "How to Apply for CM Punjab Livestock Card Scheme",  "cm-punjab", "evergreen"),
    "A18": _p("/cm-punjab-solar-tubewell-scheme/",            "How to Apply for CM Punjab Solar Tubewell Scheme",  "cm-punjab", "evergreen"),
    "A19": _p("/cm-punjab-farm-mechanization-loan/",          "How to Apply for CM Punjab Farm Mechanization Loan","cm-punjab", "evergreen"),
    "A20": _p("/apni-chhat-apna-ghar-scheme-punjab/",         "How to Apply for Apni Chhat Apna Ghar Scheme",      "cm-punjab", "evergreen"),
    "A21": _p("/cm-punjab-internship-program/",               "How to Apply for CM Punjab Internship Program",     "cm-punjab", "evergreen"),
    "A22": _p("/zewar-e-taleem-card-balance-check/",          "How to Check Zewar-e-Taleem Program Card Balance",  "cm-punjab", "evergreen"),
    "A23": _p("/cm-punjab-clinic-on-wheels/",                 "CM Punjab Clinic on Wheels Program — Complete Guide","cm-punjab","evergreen"),
    "A24": _p("/cm-punjab-ginger-subsidy-program/",           "How to Apply for Ginger Cultivation Subsidy Program","cm-punjab","evergreen"),
    "A25": _p("/all-cm-punjab-schemes/",                      "List of All CM Punjab Schemes — Complete Guide",    "cm-punjab", "evergreen", hub=True),
    "A26": _p("/cm-punjab-schemes-for-students/",             "CM Punjab Schemes for Students",                    "cm-punjab", "evergreen"),
    "A27": _p("/cm-punjab-schemes-for-farmers/",              "CM Punjab Schemes for Farmers",                     "cm-punjab", "evergreen"),
    "A28": _p("/cm-punjab-schemes-for-women/",                "CM Punjab Schemes for Women",                       "cm-punjab", "evergreen"),

    # ---- CATEGORY B: BISP / Ehsaas (15) ---------------------------------
    "B1":  _p("/bisp-eligibility-check-8171/",       "How to Check BISP Eligibility Through 8171 Web Portal", "bisp", "evergreen"),
    "B2":  _p("/bisp-8171-registration/",            "How to Register for BISP 8171 — New Registration Guide","bisp", "evergreen"),
    "B3":  _p("/bisp-payment-check-by-cnic/",        "How to Check BISP Payment Status by CNIC",              "bisp", "evergreen"),
    "B4":  _p("/ehsaas-program-eligibility-check/",  "How to Check Ehsaas Program Eligibility by CNIC",       "bisp", "evergreen"),
    "B5":  _p("/bisp-payment-through-easypaisa/",    "How to Receive BISP Payment Through Easypaisa",         "bisp", "evergreen"),
    "B6":  _p("/bisp-payment-through-jazzcash/",     "How to Receive BISP Payment Through JazzCash",          "bisp", "evergreen"),
    "B7":  _p("/bisp-taleemi-wazaif-check/",         "How to Check BISP Taleemi Wazaif Online",               "bisp", "evergreen"),
    "B8":  _p("/ehsaas-kafalat-program-registration/","How to Register for Ehsaas Kafalat Program",           "bisp", "evergreen"),
    "B9":  _p("/8171-sms-service-guide/",            "How to Use 8171 SMS Service to Check BISP Status",      "bisp", "evergreen"),
    "B10": _p("/bisp-complaint-portal/",             "How to File Complaint on BISP 8171 Portal",             "bisp", "evergreen"),
    "B11": _p("/bisp-eligibility-criteria/",         "BISP Eligibility Criteria Explained",                   "bisp", "evergreen"),
    "B12": _p("/bisp-cnic-update/",                  "How to Update CNIC for BISP Registration",              "bisp", "evergreen"),
    "B13": _p("/bisp-documents-required/",           "Documents Required for BISP Registration",              "bisp", "evergreen"),
    "B14": _p("/benazir-hari-card-check/",           "How to Check Benazir Hari Card Status by CNIC",         "bisp", "evergreen"),
    "B15": _p("/bisp-vs-ehsaas-difference/",         "Difference Between BISP and Ehsaas Program",            "bisp", "evergreen"),

    # ---- CATEGORY C: Electricity Bills & WAPDA (25) ---------------------
    "C1":  _p("/lesco-bill-online-check/",            "How to Check LESCO Bill Online by Reference Number", "electricity", "evergreen"),
    "C2":  _p("/mepco-bill-online-check/",            "How to Check MEPCO Bill Online",                     "electricity", "evergreen"),
    "C3":  _p("/fesco-bill-online-check/",            "How to Check FESCO Bill Online",                     "electricity", "evergreen"),
    "C4":  _p("/iesco-bill-online-check/",            "How to Check IESCO Bill Online",                     "electricity", "evergreen"),
    "C5":  _p("/gepco-bill-online-check/",            "How to Check GEPCO Bill Online",                     "electricity", "evergreen"),
    "C6":  _p("/pesco-bill-online-check/",            "How to Check PESCO Bill Online",                     "electricity", "evergreen"),
    "C7":  _p("/hesco-bill-online-check/",            "How to Check HESCO Bill Online",                     "electricity", "evergreen"),
    "C8":  _p("/qesco-bill-online-check/",            "How to Check QESCO Bill Online",                     "electricity", "evergreen"),
    "C9":  _p("/sepco-bill-online-check/",            "How to Check SEPCO Bill Online",                     "electricity", "evergreen"),
    "C10": _p("/tesco-bill-online-check/",            "How to Check TESCO Bill Online",                     "electricity", "evergreen"),
    "C11": _p("/k-electric-bill-online-check/",       "How to Check K-Electric Bill Online",                "electricity", "evergreen"),
    "C12": _p("/electricity-bill-reference-number/",  "How to Find Your Electricity Bill Reference Number", "electricity", "evergreen"),
    "C13": _p("/pay-electricity-bill-jazzcash/",      "How to Pay Electricity Bill Through JazzCash",       "electricity", "evergreen"),
    "C14": _p("/pay-electricity-bill-easypaisa/",     "How to Pay Electricity Bill Through Easypaisa",      "electricity", "evergreen"),
    "C15": _p("/pay-electricity-bill-bank-app/",      "How to Pay WAPDA Bill Through Bank App",             "electricity", "evergreen"),
    "C16": _p("/lesco-new-connection-apply/",         "How to Apply for New LESCO Electricity Connection",  "electricity", "evergreen"),
    "C17": _p("/mepco-new-connection-apply/",         "How to Apply for New MEPCO Electricity Connection",  "electricity", "evergreen"),
    "C18": _p("/how-to-read-electricity-bill-pakistan/","How to Read Your Electricity Bill in Pakistan",    "electricity", "evergreen"),
    "C19": _p("/fpa-on-electricity-bill/",            "What is FPA on Electricity Bill",                    "electricity", "evergreen"),
    "C20": _p("/qta-on-electricity-bill/",            "What is QTA on Electricity Bill",                    "electricity", "evergreen"),
    "C21": _p("/wapda-bill-sms-alerts/",              "How to Register for WAPDA Bill SMS Alerts",          "electricity", "evergreen"),
    "C22": _p("/download-duplicate-electricity-bill/","How to Download Duplicate Electricity Bill as PDF",  "electricity", "evergreen"),
    "C23": _p("/electricity-slab-system-pakistan/",   "How Electricity Slab System Works in Pakistan",      "electricity", "evergreen"),
    "C24": _p("/protected-vs-non-protected-consumer/","Protected vs Non-Protected Consumer Explained",      "electricity", "evergreen"),
    "C25": _p("/complaint-wrong-electricity-bill/",   "How to File Complaint Against Wrong Electricity Bill","electricity","evergreen"),

    # ---- CATEGORY D: Gas Bills (13) -------------------------------------
    "D1":  _p("/sngpl-bill-online-check/",       "How to Check SNGPL Bill Online by Consumer Number", "gas", "evergreen"),
    "D2":  _p("/ssgc-bill-online-check/",        "How to Check SSGC Bill Online",                     "gas", "evergreen"),
    "D3":  _p("/sui-gas-consumer-number/",       "How to Find Your Sui Gas Consumer Number",          "gas", "evergreen"),
    "D4":  _p("/pay-gas-bill-jazzcash/",         "How to Pay Sui Gas Bill Through JazzCash",          "gas", "evergreen"),
    "D5":  _p("/pay-gas-bill-easypaisa/",        "How to Pay Sui Gas Bill Through Easypaisa",         "gas", "evergreen"),
    "D6":  _p("/sngpl-new-connection-apply/",    "How to Apply for New SNGPL Gas Connection",         "gas", "evergreen"),
    "D7":  _p("/ssgc-new-connection-apply/",     "How to Apply for New SSGC Gas Connection",          "gas", "evergreen"),
    "D8":  _p("/complaint-wrong-gas-bill/",      "How to File Complaint for Wrong Gas Bill",          "gas", "evergreen"),
    "D9":  _p("/report-gas-leakage-pakistan/",   "How to Report Gas Leakage — Helplines Guide",       "gas", "evergreen"),
    "D10": _p("/how-to-read-gas-bill-pakistan/", "How to Read Your Sui Gas Bill",                     "gas", "evergreen"),
    "D11": _p("/gas-bill-payment-status-check/", "How to Check Sui Gas Bill Payment Status",          "gas", "evergreen"),
    "D12": _p("/sngpl-vs-ssgc-coverage/",        "SNGPL vs SSGC — Which Covers Your Area",            "gas", "evergreen"),
    "D13": _p("/gas-connection-transfer/",       "How to Transfer Gas Connection to New Owner",       "gas", "evergreen"),

    # ---- CATEGORY E: NADRA / CNIC (15) ----------------------------------
    "E1":  _p("/new-cnic-apply-documents/",     "How to Apply for New CNIC — Documents Checklist",            "nadra", "evergreen"),
    "E2":  _p("/cnic-renewal-online-nadra/",    "How to Renew CNIC Online Through Pak Identity Portal",       "nadra", "evergreen"),
    "E3":  _p("/cnic-tracking-status/",         "How to Track CNIC Application Status Online",                "nadra", "evergreen"),
    "E4":  _p("/cnic-verification-online/",     "How to Verify CNIC Online by CNIC Number",                   "nadra", "evergreen"),
    "E5":  _p("/change-address-on-cnic/",       "How to Change Address on CNIC",                              "nadra", "evergreen"),
    "E6":  _p("/change-name-cnic-after-marriage/","How to Change Name on CNIC After Marriage",                "nadra", "evergreen"),
    "E7":  _p("/b-form-online-apply/",          "How to Apply for B-Form Online for Children",                "nadra", "evergreen"),
    "E8":  _p("/nicop-apply-overseas-pakistanis/","How to Apply for NICOP — Overseas Pakistanis Guide",       "nadra", "evergreen"),
    "E9":  _p("/nadra-frc-apply/",              "How to Apply for Family Registration Certificate",           "nadra", "evergreen"),
    "E10": _p("/duplicate-cnic-lost-damaged/",  "How to Get Duplicate CNIC if Lost or Damaged",               "nadra", "evergreen"),
    "E11": _p("/cnic-first-time-documents/",    "Documents Required for CNIC — First Time Applicants",        "nadra", "evergreen"),
    "E12": _p("/cnic-vs-smart-cnic-difference/","CNIC vs Smart CNIC — What is the Difference",                "nadra", "evergreen"),
    "E13": _p("/nadra-succession-certificate/", "How to Apply for Succession Certificate Through NADRA",      "nadra", "evergreen"),
    "E14": _p("/nadra-pak-identity-app/",       "How to Use NADRA Pak Identity Mobile App",                   "nadra", "evergreen"),
    "E15": _p("/pay-nadra-fee-easypaisa-jazzcash/","How to Pay NADRA Fee Through Easypaisa or JazzCash",      "nadra", "evergreen"),

    # ---- CATEGORY F: Passport Services (13) -----------------------------
    "F1":  _p("/passport-renewal-online-pakistan/",   "How to Renew Pakistan Passport Online — DGIP Portal",       "passport", "evergreen"),
    "F2":  _p("/passport-tracking-status/",           "How to Track Pakistan Passport Application Status",         "passport", "evergreen"),
    "F3":  _p("/e-passport-pakistan-apply/",          "How to Apply for E-Passport in Pakistan",                   "passport", "evergreen"),
    "F4":  _p("/passport-documents-required/",        "Documents Required for Pakistan Passport",                  "passport", "evergreen"),
    "F5":  _p("/passport-fee-asaan-app/",             "How to Pay Passport Fee Through Passport Asaan App",        "passport", "evergreen"),
    "F6":  _p("/child-passport-pakistan/",            "How to Apply for Child Passport in Pakistan",               "passport", "evergreen"),
    "F7":  _p("/normal-vs-urgent-vs-fast-track-passport/","Normal vs Urgent vs Fast Track Passport Explained",     "passport", "evergreen"),
    "F8":  _p("/passport-online-overseas-pakistanis/","How to Apply for Passport Online for Overseas Pakistanis",  "passport", "evergreen"),
    "F9":  _p("/passport-collection-rpo/",            "How to Get Passport from RPO After Dispatch",               "passport", "evergreen"),
    "F10": _p("/passport-office-timings-pakistan/",   "Pakistan Passport Office Timings and Working Days",         "passport", "evergreen"),
    "F11": _p("/change-name-on-passport/",            "How to Change Name on Pakistan Passport",                   "passport", "evergreen"),
    "F12": _p("/official-diplomatic-passport/",       "How to Apply for Official and Diplomatic Passport",         "passport", "evergreen"),
    "F13": _p("/replace-lost-damaged-passport/",      "How to Replace Lost or Damaged Pakistan Passport",          "passport", "evergreen"),

    # ---- CATEGORY G: Vehicle & Traffic (18) -----------------------------
    "G1":  _p("/mtmis-vehicle-verification-punjab/", "How to Check Vehicle Registration Online — MTMIS Punjab", "vehicle", "evergreen"),
    "G2":  _p("/vehicle-verification-number-plate/", "How to Check Vehicle Ownership by Number Plate",          "vehicle", "evergreen"),
    "G3":  _p("/token-tax-check-online-punjab/",     "How to Check Token Tax Status Online — MTMIS",            "vehicle", "evergreen"),
    "G4":  _p("/e-challan-check-by-cnic/",           "How to Check E-Challan Online by CNIC",                   "vehicle", "evergreen"),
    "G5":  _p("/e-challan-check-vehicle-number/",    "How to Check E-Challan by Vehicle Number",                "vehicle", "evergreen"),
    "G6":  _p("/pay-e-challan-online/",              "How to Pay E-Challan Online",                             "vehicle", "evergreen"),
    "G7":  _p("/motorcycle-registration-check-punjab/","How to Check Motorcycle Registration Online",           "vehicle", "evergreen"),
    "G8":  _p("/vehicle-ownership-transfer-punjab/", "How to Transfer Vehicle Ownership in Punjab",             "vehicle", "evergreen"),
    "G9":  _p("/new-vehicle-registration-punjab/",   "How to Apply for New Vehicle Registration",               "vehicle", "evergreen"),
    "G10": _p("/vehicle-check-chassis-number/",      "How to Check Vehicle by Chassis Number",                  "vehicle", "evergreen"),
    "G11": _p("/vehicle-smart-card-punjab/",         "How to Get Smart Card for Vehicle — Punjab Excise",       "vehicle", "evergreen"),
    "G12": _p("/sindh-vehicle-verification/",        "How to Check Sindh Vehicle Registration Online",          "vehicle", "evergreen"),
    "G13": _p("/islamabad-vehicle-verification/",    "How to Check Islamabad Vehicle Registration",             "vehicle", "evergreen"),
    "G14": _p("/dispute-wrong-e-challan/",           "How to Dispute Wrong E-Challan",                          "vehicle", "evergreen"),
    "G15": _p("/e-challan-karachi-check/",           "How to Check E-Challan Karachi by Vehicle Number",        "vehicle", "evergreen"),
    "G16": _p("/what-is-mtmis/",                     "What is MTMIS — How Vehicle Verification Works",          "vehicle", "evergreen"),
    "G17": _p("/pay-token-tax-online-epay-punjab/",  "How to Pay Token Tax Online Through E-Pay Punjab",        "vehicle", "evergreen"),
    "G18": _p("/vehicles-registered-under-cnic/",    "How to Check All Vehicles Registered Under Your CNIC",    "vehicle", "evergreen"),

    # ---- CATEGORY H: Driving License / DLIMS (15) -----------------------
    "H1":  _p("/driving-license-apply-online-punjab/",  "How to Apply for Driving License Online — DLIMS Punjab", "driving", "evergreen"),
    "H2":  _p("/learner-driving-license-apply/",        "How to Apply for Learner Driving License",               "driving", "evergreen"),
    "H3":  _p("/driving-license-renewal-online/",       "How to Renew Driving License Online — DLIMS",            "driving", "evergreen"),
    "H4":  _p("/driving-license-verification-cnic/",    "How to Verify Driving License by CNIC",                  "driving", "evergreen"),
    "H5":  _p("/e-license-download-dlims/",             "How to Download E-License from DLIMS",                   "driving", "evergreen"),
    "H6":  _p("/international-driving-license-pakistan/","How to Apply for International Driving License",        "driving", "evergreen"),
    "H7":  _p("/bike-driving-license-punjab/",          "How to Apply for Bike Driving License in Punjab",        "driving", "evergreen"),
    "H8":  _p("/driving-license-test-questions/",       "Driving License Test Questions — Preparation Guide",     "driving", "evergreen"),
    "H9":  _p("/duplicate-driving-license/",            "How to Get Duplicate Driving License if Lost",           "driving", "evergreen"),
    "H10": _p("/learner-vs-regular-license/",           "Learner License vs Regular License — Difference",        "driving", "evergreen"),
    "H11": _p("/upgrade-driving-license-category/",     "How to Upgrade Driving License Category",                "driving", "evergreen"),
    "H12": _p("/check-fake-driving-license/",           "How to Check Driving License Fake or Original",          "driving", "evergreen"),
    "H13": _p("/driving-license-islamabad/",            "How to Apply for Driving License in Islamabad",          "driving", "evergreen"),
    "H14": _p("/driving-license-sindh/",                "How to Apply for Driving License in Sindh",              "driving", "evergreen"),
    "H15": _p("/driving-license-documents-required/",   "Documents Required for Driving License",                 "driving", "evergreen"),

    # ---- CATEGORY I: Solar Energy (14) ----------------------------------
    "I1":  _p("/net-metering-apply-pakistan/",      "How to Apply for Net Metering in Pakistan",                "solar", "evergreen"),
    "I2":  _p("/how-net-metering-works/",           "How Net Metering Works in Pakistan",                       "solar", "evergreen"),
    "I3":  _p("/how-many-solar-panels-needed/",     "How Many Solar Panels Do I Need for My Home",              "solar", "evergreen"),
    "I4":  _p("/on-grid-vs-off-grid-vs-hybrid-solar/","On-Grid vs Off-Grid vs Hybrid Solar System",             "solar", "evergreen"),
    "I5":  _p("/solar-panel-subsidy-punjab/",       "How to Apply for Solar Panel Subsidy in Punjab",           "solar", "evergreen"),
    "I6":  _p("/net-billing-vs-net-metering/",      "Net Billing vs Net Metering — Differences",                "solar", "evergreen"),
    "I7":  _p("/choose-solar-inverter/",            "How to Choose the Right Solar Inverter",                   "solar", "evergreen"),
    "I8":  _p("/mono-vs-poly-vs-ntype-solar-panels/","Monocrystalline vs Polycrystalline vs N-Type Explained",  "solar", "evergreen"),
    "I9":  _p("/solar-panel-warranty-pakistan/",    "How Solar Panel Warranty Works in Pakistan",               "solar", "evergreen"),
    "I10": _p("/clean-maintain-solar-panels/",      "How to Clean and Maintain Solar Panels",                   "solar", "evergreen"),
    "I11": _p("/roof-suitable-for-solar/",          "How to Check if Your Roof is Suitable for Solar",          "solar", "evergreen"),
    "I12": _p("/solar-installation-mistakes/",      "Common Solar Installation Mistakes to Avoid",              "solar", "evergreen"),
    "I13": _p("/solar-installation-timeline/",      "How Long Does Solar Installation Take",                    "solar", "evergreen"),
    "I14": _p("/tier-1-solar-panel-brands-pakistan/","Tier 1 Solar Panel Brands in Pakistan — Comparison",      "solar", "evergreen"),

    # ---- CATEGORY J: PTA & Mobile Registration (12) ---------------------
    "J1":  _p("/register-phone-pta-dirbs/",        "How to Register Mobile Phone with PTA — DIRBS Guide",     "pta", "evergreen"),
    "J2":  _p("/check-phone-pta-approved/",        "How to Check if Phone is PTA Approved",                   "pta", "evergreen"),
    "J3":  _p("/how-to-check-imei-number/",        "How to Check IMEI Number on Any Phone",                   "pta", "evergreen"),
    "J4":  _p("/pay-pta-tax-online/",              "How to Pay PTA Tax Online — PSID Payment Guide",          "pta", "evergreen"),
    "J5":  _p("/pta-cnic-vs-passport-registration/","PTA CNIC vs Passport Registration — Which to Choose",    "pta", "evergreen"),
    "J6":  _p("/unblock-pta-blocked-phone/",       "How to Unblock PTA Blocked Phone",                        "pta", "evergreen"),
    "J7":  _p("/pta-60-day-deadline/",             "What Happens if You Don't Register Phone in 60 Days",     "pta", "evergreen"),
    "J8":  _p("/register-dual-sim-phone-pta/",     "How to Register Dual SIM Phone with PTA",                 "pta", "evergreen"),
    "J9":  _p("/pta-status-check-8484-sms/",       "How to Check PTA Status by SMS (8484)",                   "pta", "evergreen"),
    "J10": _p("/dirbs-app-check-phone/",           "How to Use DIRBS App to Check Phone Status",              "pta", "evergreen"),
    "J11": _p("/register-phone-from-abroad-pta/",  "How to Register Phone Bought from Abroad",                "pta", "evergreen"),
    "J12": _p("/what-is-dirbs/",                   "What is DIRBS — Pakistan Phone Registration Explained",   "pta", "evergreen"),

    # ---- CATEGORY K: Income Tax & FBR (14) ------------------------------
    "K1":  _p("/file-income-tax-return-online/",   "How to File Income Tax Return Online — IRIS Portal", "tax", "evergreen"),
    "K2":  _p("/register-fbr-iris-portal/",        "How to Register on FBR IRIS Portal",                  "tax", "evergreen"),
    "K3":  _p("/how-to-become-tax-filer/",         "How to Become Tax Filer in Pakistan",                 "tax", "evergreen"),
    "K4":  _p("/fbr-active-taxpayer-list-check/",  "How to Check FBR Active Taxpayer List Status",        "tax", "evergreen"),
    "K5":  _p("/filer-vs-non-filer-pakistan/",     "Filer vs Non-Filer — Benefits and Differences",       "tax", "evergreen"),
    "K6":  _p("/get-ntn-number-pakistan/",         "How to Get NTN Number in Pakistan",                   "tax", "evergreen"),
    "K7":  _p("/documents-required-tax-return/",   "Documents Required for Filing Tax Return",            "tax", "evergreen"),
    "K8":  _p("/tax-asaan-app-guide/",             "How to File Tax Return Using Tax Asaan App",          "tax", "evergreen"),
    "K9":  _p("/pay-income-tax-online/",           "How to Pay Income Tax Online",                        "tax", "evergreen"),
    "K10": _p("/tax-deductions-allowed-pakistan/", "What Deductions Are Allowed in Pakistan Income Tax",  "tax", "evergreen"),
    "K11": _p("/how-salary-tax-deducted/",         "How Salary Tax is Deducted in Pakistan",              "tax", "evergreen"),
    "K12": _p("/freelancer-tax-return-pakistan/",  "How to File Tax Return for Freelancers",              "tax", "evergreen"),
    "K13": _p("/not-filing-tax-return-penalties/", "What Happens if You Don't File Tax Return",           "tax", "evergreen"),
    "K14": _p("/register-business-fbr-sales-tax/", "How to Register Business with FBR for Sales Tax",     "tax", "evergreen"),

    # ---- CATEGORY L: Mobile Wallets & Digital Payments (16) -------------
    "L1":  _p("/open-jazzcash-account/",                "How to Open JazzCash Account",                              "wallets", "evergreen"),
    "L2":  _p("/open-easypaisa-account/",               "How to Open Easypaisa Account",                             "wallets", "evergreen"),
    "L3":  _p("/jazzcash-vs-easypaisa/",                "JazzCash vs Easypaisa — Complete Comparison",               "wallets", "evergreen"),
    "L4":  _p("/jazzcash-to-bank-transfer/",            "How to Send Money from JazzCash to Bank Account",           "wallets", "evergreen"),
    "L5":  _p("/easypaisa-to-bank-transfer/",           "How to Send Money from Easypaisa to Bank Account",          "wallets", "evergreen"),
    "L6":  _p("/jazzcash-loan-apply/",                  "How to Apply for JazzCash Loan",                            "wallets", "evergreen"),
    "L7":  _p("/easypaisa-loan-apply/",                 "How to Apply for Easypaisa Loan",                           "wallets", "evergreen"),
    "L8":  _p("/pay-utility-bills-jazzcash/",           "How to Pay Utility Bills Through JazzCash",                 "wallets", "evergreen"),
    "L9":  _p("/pay-utility-bills-easypaisa/",          "How to Pay Utility Bills Through Easypaisa",                "wallets", "evergreen"),
    "L10": _p("/raast-instant-transfer/",               "How to Use RAAST for Instant Bank Transfer",                "wallets", "evergreen"),
    "L11": _p("/link-bank-account-jazzcash/",           "How to Link Bank Account with JazzCash",                    "wallets", "evergreen"),
    "L12": _p("/link-bank-account-easypaisa/",          "How to Link Bank Account with Easypaisa",                   "wallets", "evergreen"),
    "L13": _p("/jazzcash-withdraw-without-atm/",        "How to Withdraw Money Without ATM Card",                    "wallets", "evergreen"),
    "L14": _p("/jazzcash-debit-card-online-shopping/",  "How to Enable JazzCash Debit Card for Online Shopping",     "wallets", "evergreen"),
    "L15": _p("/easypaisa-to-jazzcash-transfer/",       "How to Transfer Money from Easypaisa to JazzCash",          "wallets", "evergreen"),
    "L16": _p("/raast-id-register/",                    "What is RAAST ID and How to Register",                      "wallets", "evergreen"),

    # ---- CATEGORY M: Housing & Property (12) ----------------------------
    "M1":  _p("/naya-pakistan-housing-scheme-apply/", "How to Apply for Naya Pakistan Housing Scheme", "housing", "evergreen"),
    "M2":  _p("/apni-chhat-apna-ghar-scheme/",        "Apni Chhat Apna Ghar Scheme — Complete Application Guide", "housing", "evergreen"),
    "M3":  _p("/land-record-online-punjab/",          "How to Check Land Record Online in Punjab — PLRA","housing", "evergreen"),
    "M4":  _p("/property-fard-online-check/",         "How to Check Property Fard Online",             "housing", "evergreen"),
    "M5":  _p("/mera-ghar-mera-ashiana/",             "How to Apply for Mera Ghar Mera Ashiana Scheme","housing", "evergreen"),
    "M6":  _p("/property-transfer-pakistan/",         "How to Transfer Property in Pakistan",          "housing", "evergreen"),
    "M7":  _p("/government-housing-loan-apply/",      "How to Apply for Government Housing Loan",      "housing", "evergreen"),
    "M8":  _p("/wasa-water-bill-online-check/",       "How to Check WASA Water Bill Online",           "housing", "evergreen"),
    "M9":  _p("/property-transfer-documents/",        "Documents Required for Property Transfer",      "housing", "evergreen"),
    "M10": _p("/verify-property-before-buying/",      "How to Verify Property Before Buying",          "housing", "evergreen"),
    "M11": _p("/dc-rate-property-check/",             "How to Check DC Rate of Property",              "housing", "evergreen"),
    "M12": _p("/mutation-intiqal-apply/",             "What is Mutation (Intiqal) and How to Apply",   "housing", "evergreen"),

    # ---- CATEGORY N: Calculator Tools (40) ------------------------------
    "N1":  _p("/electricity-bill-calculator/",         "Electricity Bill Calculator Pakistan",          "calc", "calc", calc_id="electricity_bill"),
    "N2":  _p("/gas-bill-calculator/",                 "Gas Bill Calculator — SNGPL / SSGC",            "calc", "calc", calc_id="gas_bill"),
    "N3":  _p("/water-bill-calculator/",               "Water Bill Calculator — WASA",                  "calc", "calc", calc_id="water_bill"),
    "N4":  _p("/solar-savings-calculator/",            "Solar Savings Calculator",                       "calc", "calc", calc_id="solar_savings"),
    "N5":  _p("/solar-panel-size-calculator/",         "Solar Panel Size Calculator",                    "calc", "calc", calc_id="solar_panel_size"),
    "N6":  _p("/electricity-unit-cost-calculator/",    "Electricity Unit Cost Calculator",               "calc", "calc", calc_id="unit_cost"),
    "N7":  _p("/ac-electricity-cost-calculator/",      "AC Electricity Cost Calculator",                 "calc", "calc", calc_id="ac_cost"),
    "N8":  _p("/ups-battery-backup-calculator/",       "UPS Battery Backup Time Calculator",             "calc", "calc", calc_id="ups_backup"),
    "N9":  _p("/generator-fuel-cost-calculator/",      "Generator Fuel Cost Calculator",                 "calc", "calc", calc_id="gen_fuel"),
    "N10": _p("/income-tax-calculator/",               "Pakistan Income Tax Calculator",                 "calc", "calc", calc_id="income_tax"),
    "N11": _p("/salary-tax-calculator/",               "Salary Tax Calculator Pakistan",                 "calc", "calc", calc_id="salary_tax"),
    "N12": _p("/pta-tax-calculator/",                  "PTA Tax Calculator — All Mobile Brands",         "calc", "calc", calc_id="pta_tax"),
    "N13": _p("/freelancer-tax-calculator/",           "Freelancer Tax Calculator Pakistan",             "calc", "calc", calc_id="freelancer_tax"),
    "N14": _p("/property-tax-calculator/",             "Property Tax Calculator Pakistan",               "calc", "calc", calc_id="property_tax"),
    "N15": _p("/vehicle-token-tax-calculator/",        "Vehicle Token Tax Calculator Punjab",            "calc", "calc", calc_id="token_tax"),
    "N16": _p("/customs-duty-calculator/",             "Customs Duty Calculator Pakistan",               "calc", "calc", calc_id="customs"),
    "N17": _p("/zakat-calculator/",                    "Zakat Calculator",                                "calc", "calc", calc_id="zakat"),
    "N18": _p("/gold-zakat-calculator/",               "Gold Zakat Calculator",                           "calc", "calc", calc_id="gold_zakat"),
    "N19": _p("/gratuity-calculator/",                 "Gratuity Calculator Pakistan",                    "calc", "calc", calc_id="gratuity"),
    "N20": _p("/loan-emi-calculator/",                 "Loan EMI Calculator",                             "calc", "calc", calc_id="loan_emi"),
    "N21": _p("/car-loan-calculator/",                 "Car Loan Calculator Pakistan",                    "calc", "calc", calc_id="car_loan"),
    "N22": _p("/markup-calculator/",                   "Markup Calculator",                               "calc", "calc", calc_id="markup"),
    "N23": _p("/fbr-penalty-calculator/",              "FBR Late Filing Penalty Calculator",              "calc", "calc", calc_id="fbr_penalty"),
    "N24": _p("/withholding-tax-calculator/",          "Withholding Tax Calculator",                      "calc", "calc", calc_id="wht"),
    "N25": _p("/rental-income-tax-calculator/",        "Rental Income Tax Calculator",                    "calc", "calc", calc_id="rental_tax"),
    "N26": _p("/cgpa-to-percentage-calculator/",       "CGPA to Percentage Calculator",                   "calc", "calc", calc_id="cgpa_to_pct"),
    "N27": _p("/percentage-to-cgpa-calculator/",       "Percentage to CGPA Calculator",                   "calc", "calc", calc_id="pct_to_cgpa"),
    "N28": _p("/gpa-calculator/",                      "GPA Calculator — 4.0 Scale",                      "calc", "calc", calc_id="gpa"),
    "N29": _p("/marks-percentage-calculator/",         "Marks Percentage Calculator",                     "calc", "calc", calc_id="marks_pct"),
    "N30": _p("/aggregate-calculator/",                "Aggregate Calculator for University Admission",   "calc", "calc", calc_id="aggregate"),
    "N31": _p("/mdcat-ecat-merit-calculator/",         "MDCAT / ECAT Merit Calculator",                   "calc", "calc", calc_id="mdcat_ecat"),
    "N32": _p("/bmi-calculator/",                      "BMI Calculator",                                   "calc", "calc", calc_id="bmi"),
    "N33": _p("/age-calculator/",                      "Age Calculator — Calculate Exact Age",            "calc", "calc", calc_id="age"),
    "N34": _p("/pregnancy-due-date-calculator/",       "Pregnancy Due Date Calculator",                    "calc", "calc", calc_id="pregnancy"),
    "N35": _p("/water-intake-calculator/",             "Water Intake Calculator",                          "calc", "calc", calc_id="water_intake"),
    "N36": _p("/percentage-calculator/",               "Percentage Calculator",                            "calc", "calc", calc_id="pct"),
    "N37": _p("/discount-calculator/",                 "Discount Calculator",                              "calc", "calc", calc_id="discount"),
    "N38": _p("/sqft-to-marla-converter/",             "Square Feet to Marla Converter",                   "calc", "calc", calc_id="sqft_to_marla"),
    "N39": _p("/marla-to-sqft-converter/",             "Marla to Square Feet Converter",                   "calc", "calc", calc_id="marla_to_sqft"),
    "N40": _p("/kanal-to-marla-converter/",            "Kanal to Marla Converter",                         "calc", "calc", calc_id="kanal_to_marla"),

    # ---- PBN BLOG ARTICLES (24) — with embedded backlinks ---------------
    "P1":  _p("/3-marla-house-construction-cost-dha-lahore/",      "3 Marla House Construction Cost in DHA Lahore — What to Expect",  "pbn", "pbn", anchor="see details",              target="https://www.pillarstone.pk/construction-cost-estimation-lahore/",  link_type="generic"),
    "P2":  _p("/per-sqft-labour-cost-different-construction-types/","Per Square Foot Labour Cost for Different Construction Types",   "pbn", "pbn", anchor="read more here",           target="https://www.pillarstone.pk/labour-rate-construction-lahore/",       link_type="generic"),
    "P3":  _p("/lda-commercial-building-regulations-need-know/",   "LDA Commercial Building Regulations You Need to Know",            "pbn", "pbn", anchor="Pillarstone",                target="https://www.pillarstone.pk/commercial-construction-lahore/",        link_type="branded"),
    "P4":  _p("/set-realistic-construction-budget-lahore/",        "How to Set a Realistic Construction Budget in Lahore",            "pbn", "pbn", anchor="Pillarstone Construction",   target="https://www.pillarstone.pk/",                                        link_type="branded"),

    "P5":  _p("/phone-overheats-new-battery-fix/",                 "Why Your Phone Overheats and How a New Battery Can Fix It",       "pbn", "pbn", anchor="see products",               target="https://advancestore.pk/collections/mobile-batteries/",              link_type="generic"),
    "P6":  _p("/gaming-earbuds-vs-music-earbuds-difference/",      "Gaming Earbuds vs Music Earbuds — What Is the Difference",        "pbn", "pbn", anchor="browse here",                 target="https://advancestore.pk/collections/wireless-earbuds/",              link_type="generic"),
    "P7":  _p("/silicone-vs-nylon-braided-cables-lasts-longer/",   "Silicone vs Nylon Braided Cables — Which Lasts Longer",           "pbn", "pbn", anchor="Advance Store",               target="https://advancestore.pk/collections/data-cables/",                   link_type="branded"),
    "P8":  _p("/complete-phone-accessory-kit-under-5000/",         "How to Build a Complete Phone Accessory Kit Under 5000 PKR",      "pbn", "pbn", anchor="Advance Store Pakistan",      target="https://advancestore.pk/shop/",                                       link_type="branded"),

    "P9":  _p("/monthly-vs-daily-colored-contact-lenses-value/",   "Monthly vs Daily Colored Contact Lenses — Which Is Better Value", "pbn", "pbn", anchor="order here",                  target="https://contactlens.pk/colored-lenses/",                              link_type="generic"),
    "P10": _p("/online-eye-test-vs-clinic-toric-prescription/",    "Online Eye Test vs Clinic Visit — Getting Your Toric Lens Prescription","pbn","pbn", anchor="browse lenses",          target="https://contactlens.pk/toric-lenses/",                                link_type="generic"),
    "P11": _p("/bella-elite-colors-amazing-wheatish-skin/",        "Top 3 Bella Elite Colors That Look Amazing on Wheatish Skin",     "pbn", "pbn", anchor="ContactLens.pk",              target="https://contactlens.pk/bella-elite/",                                 link_type="branded"),
    "P12": _p("/eye-infections-contact-lenses-prevention/",        "Eye Infections from Contact Lenses — Prevention Tips",            "pbn", "pbn", anchor="ContactLens",                  target="https://contactlens.pk/shop/",                                         link_type="branded"),

    "P13": _p("/store-perfumes-properly-hot-pakistani-weather/",   "How to Store Perfumes Properly in Hot Pakistani Weather",         "pbn", "pbn", anchor="browse perfumes",            target="https://www.houseofmusk.pk/en/perfumes/",                            link_type="generic"),
    "P14": _p("/choose-quality-bakhoor-lasts-authentic/",          "How to Choose Quality Bakhoor That Lasts and Smells Authentic",   "pbn", "pbn", anchor="find your scent",            target="https://www.houseofmusk.pk/en/bukhoor-and-mamool/",                  link_type="generic"),
    "P15": _p("/perfume-oils-perfect-pakistani-winters/",          "Perfume Oils That Are Perfect for Pakistani Winters",             "pbn", "pbn", anchor="House of Musk",                target="https://www.houseofmusk.pk/en/perfume-oils/",                        link_type="branded"),
    "P16": _p("/best-winter-perfume-scents-pakistan/",             "Best Winter Perfume Scents for Pakistan Cold Weather",            "pbn", "pbn", anchor="House of Musk Pakistan",       target="https://www.houseofmusk.pk/en/",                                      link_type="branded"),

    "P17": _p("/ingredients-look-avoid-cat-food-pakistan/",        "What Ingredients to Look For and Avoid in Cat Food Pakistan",     "pbn", "pbn", anchor="browse collection",          target="https://purr.pk/product-category/cat-food/",                          link_type="generic"),
    "P18": _p("/when-take-cat-vet-warning-signs/",                 "When to Take Your Cat to the Vet — Warning Signs in Pakistan",    "pbn", "pbn", anchor="explore range",               target="https://purr.pk/product-category/pet-healthcare-medicine/",           link_type="generic"),
    "P19": _p("/pick-right-cat-litter-accessories-pakistan/",      "How to Pick the Right Cat Litter and Accessories in Pakistan",    "pbn", "pbn", anchor="Purr.pk",                      target="https://purr.pk/product-category/pet-accessories/cat-accessories/",   link_type="branded"),
    "P20": _p("/winter-pet-care-tips-pakistani-owners/",           "Winter Pet Care Tips for Pakistani Pet Owners",                   "pbn", "pbn", anchor="Purr Pet Store",              target="https://purr.pk/",                                                    link_type="branded"),

    "P21": _p("/erp-software-helps-pakistani-exporters-compliance/","How ERP Software Helps Pakistani Exporters Manage Compliance and Orders","pbn","pbn", anchor="read more here",           target="https://intellisofterp.com/services/erp-software-pakistan",            link_type="generic"),
    "P22": _p("/lead-management-tips-pakistani-businesses-crm/",   "Lead Management Tips for Pakistani Businesses Using CRM Software","pbn", "pbn", anchor="explore solutions",          target="https://intellisofterp.com/services/crm-software-pakistan",            link_type="generic"),
    "P23": _p("/process-payroll-500-employees-under-10-minutes/",  "How to Process Payroll for 500 Employees in Under 10 Minutes",    "pbn", "pbn", anchor="IntelliSoft",                  target="https://intellisofterp.com/services/payroll-software-pakistan",        link_type="branded"),
    "P24": _p("/roi-business-software-real-numbers-pakistani-companies/","ROI of Business Software — Real Numbers from Pakistani Companies","pbn","pbn", anchor="IntelliSoftERP.com",          target="https://intellisofterp.com/",                                          link_type="branded"),
}


# ============================================================================
# CATEGORY METADATA — labels + slugs for breadcrumbs & hub displays
# ============================================================================
CATEGORIES = {
    "home":        {"label": "Home",                 "kicker": "Front Page"},
    "utility":     {"label": "Utility",              "kicker": "—"},
    "telecom":     {"label": "Telecom",              "kicker": "Carrier Bundles"},
    "cm-punjab":   {"label": "CM Punjab Schemes",    "kicker": "Provincial Schemes"},
    "bisp":        {"label": "BISP / Ehsaas",        "kicker": "Federal Welfare"},
    "electricity": {"label": "Electricity & WAPDA",  "kicker": "Utility Bills"},
    "gas":         {"label": "Sui Gas",              "kicker": "Utility Bills"},
    "nadra":       {"label": "NADRA / CNIC",         "kicker": "Identity"},
    "passport":    {"label": "Passport",             "kicker": "Travel Docs"},
    "vehicle":     {"label": "Vehicle & Traffic",    "kicker": "Excise & MTMIS"},
    "driving":     {"label": "Driving License",      "kicker": "DLIMS"},
    "solar":       {"label": "Solar Energy",         "kicker": "Net Metering"},
    "pta":         {"label": "PTA & Mobile",         "kicker": "DIRBS"},
    "tax":         {"label": "Income Tax & FBR",     "kicker": "IRIS / Filing"},
    "wallets":     {"label": "Mobile Wallets",       "kicker": "Digital Payments"},
    "housing":     {"label": "Housing & Property",   "kicker": "Real Estate"},
    "calc":        {"label": "Calculators",          "kicker": "Tools"},
    "pbn":         {"label": "Articles",             "kicker": "Editorial"},
}


# ============================================================================
# COUNTS — derived totals (run validate.py to verify)
# ============================================================================
def page_counts():
    from collections import Counter
    by_type = Counter(p["type"] for p in PAGES.values())
    by_category = Counter(p["category"] for p in PAGES.values())
    return {
        "total": len(PAGES),
        "by_type": dict(by_type),
        "by_category": dict(by_category),
    }


if __name__ == "__main__":
    from pprint import pprint
    pprint(page_counts())
