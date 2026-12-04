"""explain.py — Aegis explainability layer. Owned by P2.

For a message and P1's fitted sklearn Pipeline (TfidfVectorizer + LogisticRegression),
compute which words drove the score up.

The math: for each word in the message,
    tfidf_value(word, message) * lr.coef_[0][word_index]
= that word's contribution to the log-odds (i.e., the "push" toward scam).

FROZEN CONTRACT:
    explain_text(message: str, model) -> {"highlights": [(word, float)], "reasons": [str]}
"""
from __future__ import annotations
import os
import joblib
import numpy as np

_HERE = os.path.dirname(__file__)
_MODEL_PATH = os.path.join(_HERE, "model.joblib")

# Lazy, module-level cache. Loaded once, reused forever.
_MODEL_CACHE = None


def _load_pipeline(path: str = _MODEL_PATH):
    """Load P1's fitted Pipeline once and cache it."""
    global _MODEL_CACHE
    if _MODEL_CACHE is None:
        _MODEL_CACHE = joblib.load(path)
    return _MODEL_CACHE


def explain_text(message: str, model=None) -> dict:
    """Return top positive word contributions + those words as reasons."""
    if model is None:
        model = _load_pipeline()
    if not isinstance(message, str) or not message.strip():
        return {"highlights": [], "reasons": []}

    vec = model["tfidf"]
    lr = model["lr"]

    X = vec.transform([message])                              # 1 x n_features
    contributions = X.multiply(lr.coef_[0]).toarray()[0]      # element-wise
    names = vec.get_feature_names_out()

    # Only positive contributions (words pushing TOWARD scam).
    # Argsort descending, take top 6.
    order = np.argsort(contributions)[::-1]
    highlights = []
    for idx in order:
        if contributions[idx] <= 0:
            break
        highlights.append((str(names[idx]), round(float(contributions[idx]), 3)))
        if len(highlights) >= 6:
            break

    reasons = [w for w, _ in highlights]
    return {"highlights": highlights, "reasons": reasons}