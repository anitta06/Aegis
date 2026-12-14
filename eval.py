import pandas as pd
from model import analyze_text

THRESHOLD = 50

data = pd.read_csv("data/test_messages.csv")

tp = fp = fn = tn = 0
false_positives = []
false_negatives = []

for i in range(len(data)):
    text = data["text"][i]
    actual = data["label"][i]
    score = analyze_text(text)["score"]

    if score >= THRESHOLD:
        predicted = 1
    else:
        predicted = 0

    if predicted == 1 and actual == 1:
        tp = tp + 1
    elif predicted == 1 and actual == 0:
        fp = fp + 1
        false_positives.append((score, text))
    elif predicted == 0 and actual == 1:
        fn = fn + 1
        false_negatives.append((score, text))
    else:
        tn = tn + 1

precision = tp / (tp + fp) if (tp + fp) > 0 else 0
recall = tp / (tp + fn) if (tp + fn) > 0 else 0
f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0

print("Threshold:", THRESHOLD)
print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1:", round(f1, 2))
print()
print("Confusion matrix")
print("                 predicted scam | predicted genuine")
print("actual scam      ", tp, "           |", fn)
print("actual genuine   ", fp, "           |", tn)

false_positives.sort(reverse=True)
false_negatives.sort()

print()
print("Genuine messages wrongly flagged (highest score first):")
for score, text in false_positives[:5]:
    print(score, "-", text)

print()
print("Scams missed (lowest score first):")
for score, text in false_negatives[:5]:
    print(score, "-", text)