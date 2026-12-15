"""
Rule-based analysis engine for messages and URLs.
NEVER fetches external URLs. All analysis is static / local.
"""
import re
from typing import Any
from urllib.parse import urlparse

# ---------------------------------------------------------------------------
# Message analysis indicators
# ---------------------------------------------------------------------------
MESSAGE_INDICATORS: dict[str, dict[str, Any]] = {
    "urgency_threat": {
        "keywords": [
            "urgent", "immediately", "account suspended", "blocked", "expired",
            "last chance", "act now", "verify now", "limited time",
            "अभी", "तुरंत", "ತಕ್ಷಣ", "will be closed", "within 24 hours",
            "your account will be", "deactivated", "suspended", "disconnected",
        ],
        "patterns": [],
        "weight": 15,
        "label": "Urgency or threat language detected",
    },
    "credential_request": {
        "keywords": [
            "password", "otp", "pin", "cvv", "account number", "aadhaar",
            "pan number", "login", "enter your", "provide your", "verify your",
            "confirm your", "share the otp", "share your otp",
        ],
        "patterns": [],
        "weight": 25,
        "label": "Requests sensitive credentials or personal data",
    },
    "payment_request": {
        "keywords": [
            "send money", "transfer", "upi", "paytm", "gpay", "phonepe",
            "payment", "fee", "advance", "processing fee", "registration fee",
            "deposit", "pay now", "pay ₹", "pay rs",
        ],
        "patterns": [],
        "weight": 20,
        "label": "Contains payment or money transfer request",
    },
    "prize_scam": {
        "keywords": [
            "won", "winner", "lottery", "prize", "congratulations", "selected",
            "reward", "gift card", "lucky winner", "claim your", "kbc",
            "lakh prize", "crore prize", "cash prize",
        ],
        "patterns": [],
        "weight": 20,
        "label": "Claims prize, lottery, or unexpected reward",
    },
    "suspicious_link": {
        "keywords": [],
        "patterns": [
            r"bit\.ly",
            r"tinyurl\.com",
            r"t\.co/",
            r"short\.\w+",
            r"goo\.gl",
            r"ow\.ly",
            r"is\.gd",
            r"buff\.ly",
            r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}",
            r"https?://\d+\.",
        ],
        "weight": 15,
        "label": "Contains shortened or suspicious link",
    },
    "impersonation": {
        "keywords": [
            "rbi", "sbi", "hdfc", "icici", "axis bank", "income tax",
            "government", "police", "amazon", "flipkart", "microsoft", "google",
            "trai", "sebi", "epfo", "uidai", "irctc", "nse", "bse",
            "paytm security", "bank security", "it department",
        ],
        "patterns": [],
        "weight": 15,
        "label": "Possible impersonation of trusted organization",
    },
    "personal_info_request": {
        "keywords": [
            "your address", "date of birth", "mother name", "aadhar",
            "passport", "pan card", "voter id", "driving licence",
            "bank details", "bank account", "ifsc", "full name and address",
        ],
        "patterns": [],
        "weight": 20,
        "label": "Requests personally identifiable information",
    },
    "job_scam": {
        "keywords": [
            "work from home", "data entry", "no experience", "easy money",
            "part time job", "earn daily", "earn weekly", "salary guaranteed",
            "job offer", "selected for", "resume found", "naukri",
        ],
        "patterns": [],
        "weight": 15,
        "label": "Possible fake job offer",
    },
}

# ---------------------------------------------------------------------------
# URL analysis
# ---------------------------------------------------------------------------
TRUSTED_BRANDS = [
    "sbi", "hdfc", "icici", "axis", "paytm", "amazon", "flipkart",
    "google", "microsoft", "apple", "netflix", "rbi", "uidai",
    "incometax", "irctc", "epfo",
]

SUSPICIOUS_TLDS = {".tk", ".ml", ".ga", ".cf", ".gq", ".xyz", ".pw", ".top", ".click"}

BRAND_MISLEAD_PATTERNS = [
    r"sbi[-\.]?(?:secure|verify|login|update|bank)",
    r"hdfc[-\.]?(?:secure|verify|login|update|bank)",
    r"icici[-\.]?(?:secure|verify|login|update|bank)",
    r"amazon[-\.]?(?:secure|verify|offers?|deals?|india)",
    r"paytm[-\.]?(?:secure|verify|login|update|wallet)",
    r"google[-\.]?(?:secure|verify|login|update|drive)",
    r"microsoft[-\.]?(?:secure|verify|login|update|support)",
]


def _score_to_risk(score: int) -> str:
    if score <= 25:
        return "low"
    elif score <= 50:
        return "suspicious"
    else:
        return "high"


def _recommended_actions(risk_level: str, analysis_type: str = "message") -> list[str]:
    base = [
        "Do not share OTPs, passwords, or banking credentials with anyone.",
        "When in doubt, contact the organization directly through official channels.",
    ]
    if risk_level == "high":
        return [
            f"Do NOT interact with this {analysis_type} — it shows multiple fraud indicators.",
            "Report it to cybercrime.gov.in or call 1930.",
            "Block the sender and warn others in your contacts.",
        ] + base
    elif risk_level == "suspicious":
        return [
            f"Be cautious with this {analysis_type} — verify through official sources before acting.",
            "Do not click any links or make payments without independent verification.",
        ] + base
    else:
        return [
            "This appears low-risk, but always stay cautious online.",
            "Never share OTPs or passwords even if a message seems legitimate.",
        ]


DISCLAIMER = (
    "This analysis is based on pattern matching and heuristics. "
    "It is not a guarantee of safety or fraud. Always exercise caution and "
    "verify through official channels."
)


def analyze_message(text: str) -> dict:
    """
    Analyse the given message text for scam/fraud indicators.
    Returns a structured result dict (does NOT store or log the text).
    """
    text_lower = text.lower()
    triggered: list[dict] = []
    total_score = 0

    for key, rule in MESSAGE_INDICATORS.items():
        hit = False
        for kw in rule.get("keywords", []):
            if kw.lower() in text_lower:
                hit = True
                break
        if not hit:
            for pat in rule.get("patterns", []):
                if re.search(pat, text, re.IGNORECASE):
                    hit = True
                    break
        if hit:
            triggered.append({"label": rule["label"], "weight": rule["weight"]})
            total_score += rule["weight"]

    # Cap score
    total_score = min(total_score, 100)
    risk_level = _score_to_risk(total_score)

    return {
        "risk_level": risk_level,
        "score": total_score,
        "indicators": triggered,
        "reasons": [t["label"] for t in triggered],
        "recommended_actions": _recommended_actions(risk_level, "message"),
        "disclaimer": DISCLAIMER,
    }


def analyze_url(url: str) -> dict:
    """
    Analyse a URL for phishing / suspicious indicators.
    Never makes an HTTP request to the URL.
    """
    # Normalise
    raw = url.strip()
    if not raw.startswith(("http://", "https://")):
        raw = "http://" + raw

    triggered: list[dict] = []
    total_score = 0

    def add(label: str, weight: int) -> None:
        triggered.append({"label": label, "weight": weight})
        nonlocal total_score
        total_score += weight

    try:
        parsed = urlparse(raw)
    except Exception:
        add("Malformed URL — could not be parsed", 30)
        risk_level = _score_to_risk(min(total_score, 100))
        return {
            "risk_level": risk_level,
            "score": min(total_score, 100),
            "indicators": triggered,
            "reasons": [t["label"] for t in triggered],
            "recommended_actions": _recommended_actions(risk_level, "URL"),
            "disclaimer": DISCLAIMER,
        }

    hostname = (parsed.hostname or "").lower()
    full_url = raw.lower()

    # 1. IP address as hostname
    ip_pattern = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")
    if ip_pattern.match(hostname):
        add("IP address used instead of domain name (high risk)", 35)

    # 2. Non-standard port
    if parsed.port and parsed.port not in (80, 443):
        add(f"Non-standard port ({parsed.port}) in URL", 15)

    # 3. Excessive subdomains (more than 3 dots)
    dot_count = hostname.count(".")
    if dot_count >= 3:
        add("Excessive subdomains — common phishing technique", 20)

    # 4. Misleading brand name in subdomain / path
    for pat in BRAND_MISLEAD_PATTERNS:
        if re.search(pat, full_url, re.IGNORECASE):
            add("Trusted brand name combined with suspicious keyword", 25)
            break

    # 5. Suspicious TLD
    tld_match = re.search(r"\.[a-z]{2,6}(?:/|$|\?)", hostname + "/")
    if tld_match:
        tld = "." + tld_match.group(0).split("/")[0].lstrip(".")
        if tld in SUSPICIOUS_TLDS:
            add(f"High-risk top-level domain ({tld})", 20)

    # 6. Known brand name in path (not as the main domain — phishing indicator)
    for brand in TRUSTED_BRANDS:
        # brand in path but not as the registered domain itself
        parts = hostname.split(".")
        registered = parts[-2] if len(parts) >= 2 else hostname
        if brand in (parsed.path or "").lower() and brand not in registered:
            add(f"Brand name '{brand}' found in URL path — possible phishing", 20)
            break

    # 7. URL encoding of suspicious chars
    if "%" in url and re.search(r"%[2-7][0-9a-fA-F]", url):
        add("URL contains encoded characters — possible obfuscation", 10)

    # 8. Very long URL
    if len(raw) > 200:
        add("Unusually long URL — common phishing indicator", 10)

    # 9. Multiple redirects hinted by double http
    if full_url.count("http") > 1:
        add("URL contains multiple HTTP references — possible redirect chain", 15)

    # 10. HTTP (not HTTPS) for finance/banking related
    finance_kws = ["bank", "pay", "upi", "secure", "login", "verify", "account"]
    if parsed.scheme == "http" and any(kw in full_url for kw in finance_kws):
        add("Unencrypted HTTP connection to a finance/security-related site", 20)

    total_score = min(total_score, 100)
    risk_level = _score_to_risk(total_score)

    return {
        "risk_level": risk_level,
        "score": total_score,
        "indicators": triggered,
        "reasons": [t["label"] for t in triggered],
        "recommended_actions": _recommended_actions(risk_level, "URL"),
        "disclaimer": DISCLAIMER,
    }
