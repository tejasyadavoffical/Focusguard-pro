
from flask import Flask, render_template, jsonify
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/status")
def status():
    return jsonify({
        "app": "FocusGuard Pro",
        "status": "online",
        "message": "FocusGuard web server is running."
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
