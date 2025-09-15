from flask import Flask, request, jsonify
from flask_cors import CORS

# You need to install transformers: pip install transformers torch
from transformers import pipeline

app = Flask(__name__)
CORS(app)

# Load models (first run may download)
emotion_classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", return_all_scores=True)
sarcasm_classifier = pipeline("text-classification", model="mrm8488/t5-base-finetuned-sarcasm-twitter")

TRIGGER_WORDS = ["suicide", "depressed", "hopeless", "anxious", "panic", "worthless", "harm"]

@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    text = data.get("text", "")
    conversation = data.get("conversation", [])  # array of strings for context

    # Emotion prediction
    emotions = emotion_classifier(text)[0]
    # Convert to {label: score}
    emotion_scores = {emo['label']: float(emo['score']) for emo in emotions}

    # Sarcasm detection
    sarcasm = sarcasm_classifier(text)[0]
    sarcasm_label = sarcasm['label']
    sarcasm_score = float(sarcasm['score'])

    # Trigger word detection
    triggers = [word for word in TRIGGER_WORDS if word in text.lower()]

    # Context-aware (very basic: just echo last message)
    last_context = conversation[-1] if conversation else None

    return jsonify({
        "emotions": emotion_scores,
        "sarcasm": {"label": sarcasm_label, "score": sarcasm_score},
        "triggers": triggers,
        "context": last_context
    })

if __name__ == "__main__":
    app.run(debug=True)