"""eval_explain.py — prove the explanation is real. Owned by P2.

Reads 10 scam messages from data/test_messages.csv, prints model score,
top-5 highlighted words with contributions, and keyword_score side-by-side.
"""
from __future__ import annotations
import os
import pandas as pd

from explain import explain_text, _load_pipeline
from keyword_scorer import keyword_score
from model import analyze_text   # read-only use of P1's file

_HERE = os.path.dirname(__file__)
TEST_CSV = os.path.join(_HERE, "data", "test_messages.csv")


def main():
    df = pd.read_csv(TEST_CSV)
    scams = pd.concat([
    df[df["label"] == 1].head(5),
    df[df["label"] == 0].head(5)
])
    if len(scams) < 10:
        print(f"Warning: only {len(scams)} scam rows found in test set.")

    model = _load_pipeline()

    for i, (_, row) in enumerate(scams.iterrows(), 1):
        msg = str(row["text"])
        base = analyze_text(msg)                 # P1's score
        ex = explain_text(msg, model)            # your highlights
        kw = keyword_score(msg)                  # your fallback

        print(f"\n{'=' * 70}\n[{i}] {msg[:90]}{'...' if len(msg) > 90 else ''}")
        print(f"  model score  : {base['score']:>3}  ({base['model']})")
        print(f"  keyword score: {kw['score']:>3}  reasons={kw['reasons']}")
        print(f"  top highlights (word, contribution):")
        for w, c in ex["highlights"][:5]:
            print(f"      {w!r:<25} {c:+.3f}")


if __name__ == "__main__":
    main()