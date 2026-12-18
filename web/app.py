import os
import requests
from flask import Flask, render_template_string, request

app = Flask(__name__)
QUOTES_URL = os.environ["QUOTES_URL"]

PAGE = """
<h1>Random Quote</h1>
<form>
  <select name="category">
    <option value="">any</option>
    <option value="motivation">motivation</option>
    <option value="devops">devops</option>
  </select>
  <button>Get quote</button>
</form>
<p>{{ text }}</p>
"""

@app.get("/")
def home():
    category = request.args.get("category", "")
    reply = requests.get(QUOTES_URL, params={"category": category}, timeout=3)
    return render_template_string(PAGE, text=reply.json()["text"])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)