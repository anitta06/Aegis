"""keyword.py — rule-based NLP fallback scorer. Owned by P2.

Used when model.joblib is missing/unreadable. Pure keyword groups with weights.

FROZEN CONTRACT:
    keyword_score(message: str) -> {"score": int 0-100, "reasons": [str]}
"""
from __future__ import annotations

# group_name -> (list of phrases, per-group weight)
_GROUPS = {
    "urgency": (["urgent", "immediately", "expires today", "last warning"], 15),
    "kyc":     (["kyc", "verify", "re-verify", "update your account"], 20),
    "otp":     (["otp", "one time password", "share otp"], 20),
    "money":   (["lottery", "winner", "prize", "cashback", "refund"], 15),
    "action":  (["click", "link", "verify now", "pay now"], 10),
}


def keyword_score(message: str) -> dict:
    if not isinstance(message, str) or not message.strip():
        return {"score": 0, "reasons": []}

    low = message.lower()
    total = 0
    reasons = []
    for group, (phrases, weight) in _GROUPS.items():
        if any(p in low for p in phrases):
            total += weight
            reasons.append(group)

    return {"score": min(total, 100), "reasons": reasons}