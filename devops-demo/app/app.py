from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to AhmedWin's DevOps Demo!",
        "status": "healthy",
        "host": socket.gethostname(),
        "version": os.getenv("APP_VERSION", "1.0.0")
    })

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/info")
def info():
    return jsonify({
        "app": "devops-demo",
        "author": "AhmedWin",
        "environment": os.getenv("ENV", "development"),
        "python_path": os.getenv("PYTHONPATH", "default")
    })

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
