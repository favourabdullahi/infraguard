import random
from flask import Flask, jsonify, request

app = Flask(__name__)

QUOTES = [
    {"text": "Start where you are.", "category": "motivation"},
    {"text": "Small steps still move you forward.", "category": "motivation"},
    {"text": "Automate the boring things.", "category": "devops"},
    {"text": "Monitor what matters.", "category": "devops"},
]

@app.get("/quote")
def quote():
    category = request.args.get("category")
    matches = [q for q in QUOTES if not category or q["category"] == category]
    if not matches:
        return jsonify(error="unknown category"), 404
    return jsonify(random.choice(matches))

@app.get("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)