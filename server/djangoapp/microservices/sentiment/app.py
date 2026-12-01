from pathlib import Path

import nltk
from flask import Flask, jsonify
from nltk.sentiment.vader import SentimentIntensityAnalyzer

nltk.data.path.insert(
    0, str(Path(__file__).resolve().parent.parent)
)

app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()


@app.route("/analyze/<path:text>", methods=["GET"])
def analyze(text):
    scores = analyzer.polarity_scores(text)
    compound = scores["compound"]

    if compound >= 0.05:
        sentiment = "positive"
    elif compound <= -0.05:
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return jsonify({"sentiment": sentiment})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)
