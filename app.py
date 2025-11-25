# Replace app.py with this version that has clearly test-only credentials
cat > app.py << 'EOF'
# app.py - Intentionally Vulnerable Code
from flask import Flask, request, jsonify
import sqlite3
import os
import pickle
import subprocess
import hashlib

app = Flask(__name__)

# Vulnerability 1: SQL Injection
@app.route('/user/<username>')
def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # Direct string concatenation - SQL injection risk
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    result = cursor.fetchone()
    return jsonify(result)

# Vulnerability 2: Command Injection
@app.route('/ping')
def ping_server():
    host = request.args.get('host')
    # Unsanitized user input in shell command
    result = subprocess.run(f'ping -c 4 {host}', shell=True, capture_output=True)
    return result.stdout

# Vulnerability 3: Insecure Deserialization
@app.route('/load_config', methods=['POST'])
def load_config():
    config_data = request.data
    # Pickle deserialization of untrusted data
    config = pickle.loads(config_data)
    return jsonify(config)

# Vulnerability 4: Hardcoded Credentials
DATABASE_PASSWORD = "admin123"
API_SECRET = "test_secret_12345_FAKE"  # Changed from API_KEY

# Vulnerability 5: Path Traversal
@app.route('/download')
def download_file():
    filename = request.args.get('file')
    # No path sanitization
    with open(f'./uploads/{filename}', 'rb') as f:
        return f.read()

# Vulnerability 6: Weak Cryptography
@app.route('/hash_password')
def hash_password():
    password = request.args.get('password')
    # MD5 is cryptographically broken
    hashed = hashlib.md5(password.encode()).hexdigest()
    return jsonify({'hash': hashed})

# Vulnerability 7: Missing Authentication
@app.route('/admin/delete_user/<user_id>')
def delete_user(user_id):
    # No authentication check for admin endpoint
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(f"DELETE FROM users WHERE id = {user_id}")
    conn.commit()
    return jsonify({'status': 'deleted'})

# Vulnerability 8: Sensitive Data Exposure
@app.route('/debug')
def debug_info():
    # Exposing sensitive system information
    return jsonify({
        'env_vars': dict(os.environ),
        'database_password': DATABASE_PASSWORD
    })

if __name__ == '__main__':
    # Vulnerability 9: Debug mode in production
    app.run(debug=True, host='0.0.0.0')
EOF