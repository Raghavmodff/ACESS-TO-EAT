from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

app = Flask(__name__, static_folder=STATIC_DIR, static_url_path="/static")
CORS(app)


@app.route("/")
@app.route("/website")
def serve_website():
    index_file = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_file):
        return send_from_directory(STATIC_DIR, "index.html")
    return jsonify({
        "success": False,
        "error": "MISSING_INDEX",
        "message": "static/index.html not found"
    }), 404


@app.route("/health")
def health_check():
    return jsonify({"success": True, "status": "ok"}), 200


@app.errorhandler(404)
def not_found(error):
    index_file = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_file):
        return send_from_directory(STATIC_DIR, "index.html")
    return jsonify({
        "success": False,
        "error": "NOT_FOUND",
        "message": "Endpoint not found"
    }), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({
        "success": False,
        "error": "SERVER_ERROR",
        "message": "Internal server error"
    }), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port, debug=False)
