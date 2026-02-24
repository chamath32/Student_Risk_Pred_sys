from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Flask is running!"

if __name__ == "__main__":
    app.run(debug=True)


import random

@app.route("/train", methods=["POST"])
def train():
    return jsonify({
        "accuracy": round(random.uniform(0.7, 0.95), 2),
        "f1": round(random.uniform(0.7, 0.95), 2)
    })