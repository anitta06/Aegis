import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

data = pd.read_csv("data/messages.csv")
data = data[data["language"] == "en"]

model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)),
    ("lr", LogisticRegression(class_weight="balanced", max_iter=1000)),
])

model.fit(data["text"], data["label"])
joblib.dump(model, "model.joblib")

print("Rows used:", len(data))
print("Train accuracy:", model.score(data["text"], data["label"]))