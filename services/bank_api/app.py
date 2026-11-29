"""Mock Bank API – live transaction screening demo (port 5000).

NOTE: reconstructed to match `templates/index.html` (polls GET /transactions) and
`trigger_transaction.py` (POST / with amount, device, location). Rule thresholds
below are illustrative - swap in your original logic if you have it.
"""
from datetime import datetime

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

balance = 50000.0
transactions = []

TRUSTED_DEVICES = {"iphone 14", "samsung s23", "pixel 8", "oneplus 11"}
HIGH_RISK_LOCATIONS = {"unknown", "tor", "vpn", "nigeria", "north korea"}
AMOUNT_LIMIT = 20000


def screen(amount, device, location):
    """Return (status, reason) using simple fraud rules."""
    if amount > AMOUNT_LIMIT:
        return "blocked", "Amount above limit"
    if location.strip().lower() in HIGH_RISK_LOCATIONS:
        return "blocked", "High-risk location"
    if device.strip().lower() not in TRUSTED_DEVICES and amount > AMOUNT_LIMIT / 4:
        return "blocked", "Unrecognised device with large amount"
    return "approved", "OK"


@app.route("/", methods=["GET", "POST"])
def index():
    global balance
    if request.method == "POST":
        data = request.get_json(force=True)
        try:
            amount = float(data["amount"])
        except (KeyError, TypeError, ValueError):
            return jsonify({"error": "amount must be a number"}), 400
        device = str(data.get("device", "unknown"))
        location = str(data.get("location", "unknown"))

        status, reason = screen(amount, device, location)
        if status == "approved":
            balance -= amount
        transactions.insert(0, {
            "amount": amount, "device": device, "location": location,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "status": status,
        })
        return jsonify({"status": status, "reason": reason, "balance": balance})
    return render_template("index.html", balance=balance, transactions=transactions)


@app.route("/transactions")
def get_transactions():
    return jsonify({"balance": balance, "transactions": transactions})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
