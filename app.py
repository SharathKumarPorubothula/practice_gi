
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to GitHub Actions Demo"
    })


@app.route("/add/<int:a>/<int:b>")
def add_numbers(a, b):
    return jsonify({
        "result": a + b
    })


if __name__ == "__main__":
    app.run(debug=True)
