
"""explain.py — Aegis explainability layer. Owned by P2.

Computes positive TF-IDF feature contributions toward scam prediction.

FROZEN CONTRACT:
    explain_text(message: str, model) ->
    {"highlights": [(word, float)], "reasons": [str]}
"""

from __future__ import annotations

import os
import joblib
import numpy as np

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

_HERE = os.path.dirname(__file__)
_MODEL_PATH = os.path.join(_HERE, "model.joblib")

_MODEL_CACHE = None

# Generic words that do not provide useful scam explanations.
STOPWORDS = set(ENGLISH_STOP_WORDS) | {
    "now", "today", "please", "dear", "customer",
    "your", "you", "our", "will", "be", "to",
    "and", "the", "is", "are", "for", "at",
    "in", "on", "with", "from", "it", "this",
    "that", "have", "has", "been", "can"
}


def _load_pipeline(path: str = _MODEL_PATH):
    """Load P1's fitted Pipeline once and cache it."""
    global _MODEL_CACHE

    if _MODEL_CACHE is None:
        _MODEL_CACHE = joblib.load(path)

    return _MODEL_CACHE


def _is_useful_feature(feature: str) -> bool:
    """Filter generic words while preserving meaningful phrases."""

    words = feature.lower().split()

    # Ignore features made entirely of stopwords.
    if all(word in STOPWORDS for word in words):
        return False

    # Ignore very short features.
    if len(feature) <= 1:
        return False

    return True


def explain_text(message: str, model=None) -> dict:
    """Return meaningful positive contributions and reasons."""

    if not isinstance(message, str) or not message.strip():
        return {"highlights": [], "reasons": []}

    if model is None:
        model = _load_pipeline()

    vec = model["tfidf"]
    lr = model["lr"]

    X = vec.transform([message])
    contributions = X.multiply(lr.coef_[0]).toarray()[0]
    names = vec.get_feature_names_out()

    order = np.argsort(contributions)[::-1]

    highlights = []

    for idx in order:
        contribution = contributions[idx]

        if contribution <= 0:
            break

        word = str(names[idx])

        if not _is_useful_feature(word):
            continue

        highlights.append(
            (word, round(float(contribution), 3))
        )

        if len(highlights) >= 6:
            break

    reasons = [word for word, _ in highlights]

    return {
        "highlights": highlights,
        "reasons": reasons
    }
