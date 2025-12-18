from flask import Flask, request
import re
import urllib.parse
from collections import defaultdict
from datetime import datetime

app = Flask(__name__)

# ---------- RULES ----------
BLOCK_PATTERNS = [
    r"or\s+1=1",
    r"union\s+select",
    r"<script.*?>",
]

RATE_LIMIT = 30
hits = defaultdict(int)

# ---------- LOG ----------
def log_attack(ip, reason, data):
    with open("waf.log", "a") as f:
        f.write(f"{datetime.now()} | {ip} | {reason} | {data}\n")

# ---------- WAF ----------
@app.before_request
def waf():
    ip = request.remote_addr
    hits[ip] += 1

    if hits[ip] > RATE_LIMIT:
        log_attack(ip, "Rate limit exceeded", request.full_path)
        return "Blocked: Too many requests", 429

    # ✅ only user input + decode
    raw_data = request.full_path + str(request.form)
    data = urllib.parse.unquote(raw_data).lower()

    for pattern in BLOCK_PATTERNS:
        if re.search(pattern, data):
            log_attack(ip, "Malicious pattern", data)
            return "Blocked by WAF", 403

# ---------- ROUTE ----------
@app.route("/")
def home():
    return "WAF running securely"

# ---------- RUN ----------
if __name__ == "__main__":
    app.run()
