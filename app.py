"""
BankGuard AI - Real-time Fraud Detection (Google Cloud Edition)
"""

import os
import random
import threading
import time
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template_string
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GOOGLE_CLOUD_PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
BQ_DATASET = os.getenv("BQ_DATASET", "bankguard")
BQ_TABLE = os.getenv("BQ_TABLE", "transactions")

gemini_model = None
if GEMINI_API_KEY:
    try:
        import google.generativeai as genai
        genai.configure(api_key=GEMINI_API_KEY)
        gemini_model = genai.GenerativeModel("gemini-3.1-flash-lite")
    except Exception as e:
        print(f"[WARN] Gemini not available: {e}")

bq_client = None
if GOOGLE_CLOUD_PROJECT:
    try:
        from google.cloud import bigquery
        bq_client = bigquery.Client(project=GOOGLE_CLOUD_PROJECT)
    except Exception as e:
        print(f"[WARN] BigQuery not available: {e}")

recent_transactions = []
MAX_HISTORY = 50
accounts = ["ACC001", "ACC002", "ACC003", "ACC004", "ACC005"]
locations = ["Dhaka", "Chittagong", "London", "Dubai", "Unknown"]
transaction_history = {}

def detect_fraud(account_id, amount, location, hour):
    reasons = []
    if amount > 15000:
        reasons.append("Large amount")
    if location in ["Dubai", "Unknown"]:
        reasons.append("Suspicious location")
    if hour == 3:
        reasons.append("Unusual hour")
    history = transaction_history.get(account_id, [])
    recent = [t for t in history if time.time() - t < 15]
    if len(recent) >= 3:
        reasons.append("Rapid transactions")
    return ("SUSPICIOUS", reasons) if reasons else ("NORMAL", reasons)

def explain_with_gemini(transaction, reasons):
    if not reasons:
        return "Transaction matches normal spending behavior."
    if gemini_model is None:
        return "Flagged due to: " + ", ".join(reasons) + "."
    prompt = (
        "You are a bank fraud analyst assistant. In ONE short sentence, "
        "explain to a bank operator why this transaction was flagged. "
        "Be concrete and calm, no more than 30 words.\n\n"
        f"Account: {transaction['account_id']}\n"
        f"Amount: {transaction['amount']} BDT\n"
        f"Location: {transaction['location']}\n"
        f"Hour: {transaction['hour']}:00\n"
        f"Flags triggered: {', '.join(reasons)}\n"
    )
    try:
        response = gemini_model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"[WARN] Gemini call failed: {e}")
        return "Flagged due to: " + ", ".join(reasons) + "."

def log_to_bigquery(transaction):
    if bq_client is None:
        return
    table_id = f"{GOOGLE_CLOUD_PROJECT}.{BQ_DATASET}.{BQ_TABLE}"
    try:
        errors = bq_client.insert_rows_json(table_id, [transaction])
        if errors:
            print(f"[WARN] BigQuery insert errors: {errors}")
    except Exception as e:
        print(f"[WARN] BigQuery insert failed: {e}")

def transaction_worker():
    print("BankGuard AI - Starting real-time monitoring...")
    while True:
        account_id = random.choice(accounts)
        amount = random.randint(500, 25000)
        location = random.choice(locations)
        now = datetime.now(timezone.utc)
        hour = now.hour
        transaction_history.setdefault(account_id, []).append(time.time())
        status, reasons = detect_fraud(account_id, amount, location, hour)
        transaction = {
            "account_id": account_id,
            "amount": amount,
            "location": location,
            "hour": hour,
            "status": status,
            "fraud_reasons": ", ".join(reasons) if reasons else "None",
            "timestamp": now.strftime("%Y-%m-%d %H:%M:%S UTC"),
        }
        transaction["explanation"] = explain_with_gemini(transaction, reasons)
        log_to_bigquery(transaction)
        recent_transactions.insert(0, transaction)
        del recent_transactions[MAX_HISTORY:]
        print(f"[{status}] {account_id} | {amount} BDT | {location} | {reasons}")
        time.sleep(10)

DASHBOARD_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>BankGuard AI - Live Fraud Monitor</title>
    <meta http-equiv="refresh" content="3">
    <style>
        body { font-family: Arial, sans-serif; background: #0b1c33; color: #eee; margin: 0; padding: 24px; }
        h1 { color: #4fd1ff; }
        table { width: 100%; border-collapse: collapse; margin-top: 16px; }
        th, td { padding: 10px; text-align: left; border-bottom: 1px solid #24406b; font-size: 14px; }
        th { color: #9fd8ff; }
        .SUSPICIOUS { background: #4a1414; color: #ff8b8b; font-weight: bold; }
        .NORMAL { background: #123a22; color: #8bffab; font-weight: bold; }
    </style>
</head>
<body>
    <h1>BankGuard AI - Live Fraud Monitor</h1>
    <p>Google Cloud edition - Gemini-explained alerts - auto-refreshes every 3s</p>
    <table>
        <tr><th>Time</th><th>Account</th><th>Amount (BDT)</th><th>Location</th><th>Status</th><th>Explanation</th></tr>
        {% for t in transactions %}
        <tr class="{{ t.status }}">
            <td>{{ t.timestamp }}</td><td>{{ t.account_id }}</td><td>{{ t.amount }}</td>
            <td>{{ t.location }}</td><td>{{ t.status }}</td><td>{{ t.explanation }}</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

@app.route("/")
def dashboard():
    return render_template_string(DASHBOARD_HTML, transactions=recent_transactions)

@app.route("/api/transactions")
def api_transactions():
    return jsonify(recent_transactions)

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

worker_thread = threading.Thread(target=transaction_worker, daemon=True)
worker_thread.start()

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
