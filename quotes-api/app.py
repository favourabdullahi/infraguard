import os
import psycopg2
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

SEED_QUOTES = [
    "Simplicity is the ultimate sophistication.",
    "Automate the boring stuff.",
    "Infrastructure should be cattle, not pets.",
]

def get_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )

def init_db():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS quotes (
                id SERIAL PRIMARY KEY,
                text TEXT NOT NULL
            )
        """)
        cur.execute("SELECT COUNT(*) FROM quotes")
        if cur.fetchone()[0] == 0:
            for q in SEED_QUOTES:
                cur.execute("INSERT INTO quotes (text) VALUES (%s)", (q,))

init_db()

@app.route("/quote", methods=["GET"])
def random_quote():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT text FROM quotes ORDER BY RANDOM() LIMIT 1")
        row = cur.fetchone()
    return jsonify({"quote": row[0] if row else None})

@app.route("/quote", methods=["POST"])
def add_quote():
    text = (request.get_json(silent=True) or {}).get("text", "").strip()
    if not text:
        return jsonify({"error": "text is required"}), 400
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("INSERT INTO quotes (text) VALUES (%s) RETURNING id", (text,))
        new_id = cur.fetchone()[0]
    return jsonify({"id": new_id, "quote": text}), 201
@app.route("/health")
def health():
    return {"status": "ok"}, 200
