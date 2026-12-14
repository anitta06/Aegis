import os
import joblib

MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.joblib")
_model = None


def analyze_text(message):
    global _model
    if _model is None:
        if not os.path.exists(MODEL_PATH):
            return {"score": 0, "reasons": [], "model": "keyword"}
        _model = joblib.load(MODEL_PATH)

    prob = _model.predict_proba([message])[0][1]
    return {"score": int(prob * 100), "reasons": [], "model": "tfidf_lr"}