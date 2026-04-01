"""
app.py — Flask backend for Movie Sentiment Analyzer
Run: python app.py
Requires: lr_model.pkl and tfidf_vectorizer.pkl in same directory
"""

from flask import Flask, request, jsonify, render_template
import pickle
import re

app = Flask(__name__)

# ── Load saved model & vectorizer ────────────────────────────────────────────
with open('lr_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('tfidf_vectorizer.pkl', 'rb') as f:
    tfidf = pickle.load(f)


# ── Text cleaner (must match training) ───────────────────────────────────────
def clean_text(text):
    text = text.lower()
    text = re.sub(r'<.*?>', '', text)
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


# ── Routes ────────────────────────────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    review = data.get('review', '').strip()

    if not review:
        return jsonify({'error': 'No review provided'}), 400

    cleaned   = clean_text(review)
    vectorized = tfidf.transform([cleaned])
    prediction = model.predict(vectorized)[0]
    confidence = model.predict_proba(vectorized)[0]

    return jsonify({
        'sentiment':   'positive' if prediction == 1 else 'negative',
        'confidence':  float(confidence[prediction]),
        'word_count':  len(review.split())
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
