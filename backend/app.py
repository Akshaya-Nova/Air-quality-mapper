from flask import Flask, jsonify
from fetch_data import get_data

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello! My air quality app is running."


@app.route("/api/data")
def api_data():
    return jsonify(get_data())


if __name__ == "__main__":
    app.run(debug=True)