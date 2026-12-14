
import pandas as pd
import re

from model import analyze_text
from explain import explain_text
from urlcheck import check_url
from combine import combine


# Read held-out test dataset
data = pd.read_csv("data/test_messages.csv")

actual_labels = []
predicted_scores = []

print("Starting calibration...\n")


# Process every test message
for index, row in data.iterrows():

    message = str(row["text"])
    actual_label = int(row["label"])

    # P1: Text scam detection
    text_result = analyze_text(message)

    # P2: Explainability
    explain_result = explain_text(message)

    # P3: Extract all URLs
    urls = re.findall(
        r'(?:https?://|www\.)[^\s]+|(?<![@\w])(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(?:/[^\s]*)?',
        message
    )

    url_result = None

    # Check every detected URL
    if urls:

        url_results = []

        for url in urls:

            url = url.rstrip(".,;!?)")

            if url.startswith("www."):
                url = "http://" + url
            elif not url.startswith(("http://", "https://")):
                url = "http://" + url

            result = check_url(url)
            url_results.append(result)

        # Select the URL with the highest risk score
        url_result = max(
            url_results,
            key=lambda result: result["score"]
        )

    # P4: Combine results
    final_result = combine(
        text_result,
        url_result,
        explain_result
    )

    actual_labels.append(actual_label)
    predicted_scores.append(final_result["score"])


# Evaluate thresholds
thresholds = [35, 50, 65]

print("CALIBRATION RESULTS")
print("===================")

for threshold in thresholds:

    tp = 0
    fp = 0
    fn = 0
    tn = 0

    for actual, score in zip(actual_labels, predicted_scores):

        predicted = 1 if score >= threshold else 0

        if actual == 1 and predicted == 1:
            tp += 1
        elif actual == 0 and predicted == 1:
            fp += 1
        elif actual == 1 and predicted == 0:
            fn += 1
        else:
            tn += 1

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0

    print(f"\nThreshold: {threshold}")
    print("True Positives:", tp)
    print("False Positives:", fp)
    print("False Negatives:", fn)
    print("True Negatives:", tn)
    print("Precision:", round(precision, 3))
    print("Recall:", round(recall, 3))


# Calculate standard risk bucket counts
high = sum(score >= 65 for score in predicted_scores)
medium = sum(35 <= score < 65 for score in predicted_scores)
low = sum(score < 35 for score in predicted_scores)

print("\nRISK BUCKET COUNTS")
print("==================")
print("High:", high)
print("Medium:", medium)
print("Low:", low)
print("Total:", high + medium + low)
