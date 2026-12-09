import os
import socket

from flask import Flask, jsonify, render_template

app = Flask(__name__)

APP_NAME = "CloudPulse Lite"
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_ENV = os.getenv("APP_ENV", "Development")


@app.route("/")
def home():
    return render_template(
        "index.html",
        app_name=APP_NAME,
        version=APP_VERSION,
        environment=APP_ENV
    )


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/api/info")
def info():
    return jsonify({
        "application": APP_NAME,
        "version": APP_VERSION,
        "environment": APP_ENV,
        "hostname": socket.gethostname()
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)