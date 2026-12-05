import os
import time
import logging
from flask import Flask, request, jsonify, render_template
from db_setup import get_connection, init_db

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Initialize MySQL tables on startup
try:
    init_db()
except Exception as e:
    logger.warning(f"Database init warning (check MySQL connection in .env): {e}")

@app.route('/', methods=['GET'])
def index():
    """Renders the simple clean login page."""
    return render_template('index.html')

@app.route('/api/login', methods=['POST'])
def login():
    """
    VULNERABLE LOGIN ENDPOINT:
    Directly concatenates untrusted username and password into the MySQL query string.
    Vulnerable to Authentication Bypass, Tautology (' OR '1'='1), Time-based delay (SLEEP), etc.
    """
    data = request.get_json() or {}
    username = data.get('username', '')
    password = data.get('password', '')

    # INTENTIONALLY VULNERABLE: Direct string interpolation without parameterized queries
    query = f"SELECT id, username, email, full_name, department, role, phone, city, salary FROM users WHERE username = '{username}' AND password = '{password}';"
    
    t0 = time.time()
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute(query)
            user = cur.fetchone()
        conn.close()
        elapsed = round(time.time() - t0, 3)

        if user:
            return jsonify({
                "success": True,
                "message": f"Login successful! Welcome, {user['username']}.",
                "user": user,
                "executed_query": query,
                "latency_sec": elapsed
            }), 200
        else:
            return jsonify({
                "success": False,
                "message": "Invalid username or password.",
                "executed_query": query,
                "latency_sec": elapsed
            }), 401
    except Exception as e:
        elapsed = round(time.time() - t0, 3)
        return jsonify({
            "success": False,
            "error": str(e),
            "executed_query": query,
            "latency_sec": elapsed
        }), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint to test MySQL connectivity."""
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT VERSION() AS ver;")
            row = cur.fetchone()
        conn.close()
        return jsonify({
            "status": "online",
            "database": "MySQL",
            "version": row.get('ver') if row else "unknown"
        }), 200
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.getenv("TARGET_APP_PORT", 8080))
    print("=" * 60)
    print(f"[*] Vulnerable Login Target App (MySQL) starting...")
    print(f"[*] URL: http://localhost:{port}")
    print("=" * 60)
    app.run(host='0.0.0.0', port=port, debug=False)

