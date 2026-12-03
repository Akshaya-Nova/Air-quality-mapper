from flask import Flask, jsonify, send_from_directory
from fetch_data import get_data

app = Flask(__name__, static_folder="../frontend", static_url_path="")


@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/api/data")
def api_data():
    return jsonify(get_data())


if __name__ == "__main__":
    app.run(debug=True)