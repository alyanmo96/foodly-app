from flask import Flask, request
import os, logging
from logging.handlers import RotatingFileHandler

app = Flask(__name__)

LOG_DIR = "/app/logs"
os.makedirs(LOG_DIR, exist_ok=True)
handler = RotatingFileHandler(os.path.join(LOG_DIR, "app.log"),
                              maxBytes=1_000_000, backupCount=3)
handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
handler.setLevel(logging.INFO)
app.logger.addHandler(handler)
app.logger.setLevel(logging.INFO)

@app.before_request
def log_req():
    app.logger.info("Request: %s %s from %s", request.method, request.path, request.remote_addr)

@app.route("/")
def home():
    return "Hello from Foodly in Docker!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
