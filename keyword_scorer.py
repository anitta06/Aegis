
"""keyword_scorer.py — rule-based NLP fallback scorer. Owned by P2."""

import re

_GROUPS = {
    "urgency": (
        [
            "urgent", "immediately", "expires today",
            "last warning", "account suspended",
            "will be blocked"
        ],
        15
    ),

    "kyc_identity": (
        [
            "kyc", "aadhaar", "pan card",
            "verify your account", "update your account",
            "sim blocked"
        ],
        20
    ),

    "credentials": (
        [
            "otp", "one time password", "share otp",
            "bank account number", "account details",
            "password", "pin"
        ],
        25
    ),

    "lottery_prize": (
        [
            "lottery", "lucky draw", "winner", "won",
            "prize", "10 lakh", "cashback",
            "claim your prize"
        ],
        20
    ),

    "fake_jobs": (
        [
            "work from home", "online reviewers",
            "earn rs", "daily income", "hiring",
            "task job", "telegram task"
        ],
        20
    ),

    "advance_payment": (
        [
            "deposit", "registration fee", "training fee",
            "pay rs", "unlock tasks", "activate your account",
            "shipping fee"
        ],
        25
    ),

    "suspicious_action": (
        [
            "click", "link", "verify now",
            "pay now", "reply with", "join now"
        ],
        10
    ),
}


def keyword_score(message: str) -> dict:
    if not isinstance(message, str) or not message.strip():
        return {"score": 0, "reasons": []}

    low = message.lower()
    total = 0
    reasons = []

    for group, (phrases, weight) in _GROUPS.items():
        matched = any(
            re.search(
                r'(?<!\w)' + re.escape(phrase) + r'(?!\w)',
                low
            )
            for phrase in phrases
        )

        if matched:
            total += weight
            reasons.append(group)

    return {
        "score": min(total, 100),
        "reasons": reasons
    }
