from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)


# ============================================
# SERVE FRONTEND
# ============================================
@app.route('/')
def serve_website():
    return send_from_directory('static', 'index.html')

# ============================================
# 404 FALLBACK
# ============================================
@app.errorhandler(404)
def not_found(error):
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


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    print("=" * 50)
    print("  FF Token Studio — Frontend Server")
    print("=" * 50)
    print(f"  Local:    http://localhost:{port}/")
    print(f"  Health:   http://localhost:{port}/health")
    print(f"  Backend:  https://nrender.com")
    print("=" * 50)
    app.run(host='0.0.0.0', port=port, debug=True)
