from flask import Flask, request, jsonify, render_template
from textblob import TextBlob

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    text = data.get('text', '')

    if not text:
        return jsonify({"error": "No text provided"}), 400

    analysis = TextBlob(text)
    sentiment = analysis.sentiment

    if sentiment.polarity < 0:
        feedback = "Your speech sounds a bit hesitant. Try to speak with more confidence and positivity!"
        sentiment_label = "hesitant"
    elif sentiment.subjectivity < 0.5:
        feedback = "Your speech is quite factual. Try to express more personal opinions and emotions to sound more authoritative."
        sentiment_label = "neutral"
    else:
        feedback = "Great job! Your speech sounds confident and engaging. Keep it up!"
        sentiment_label = "positive"

    return jsonify({
        "feedback": feedback,
        "sentiment": sentiment_label,
        "polarity": round(sentiment.polarity, 3),
        "subjectivity": round(sentiment.subjectivity, 3)
    })


if __name__ == '__main__':
    app.run(debug=True)
