import os
import time
import datetime
import jwt
from flask import Flask, jsonify, request

app = Flask(__name__)
SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'super-secret-production-key')

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "UP",
        "service": "auth-service",
        "timestamp": datetime.datetime.utcnow().isoformat()
    }), 200

@app.route('/api/v1/auth/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username', 'user@example.com')
    password = data.get('password', 'password')

    if username and password:
        payload = {
            'user_id': 'usr_102030',
            'username': username,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
        return jsonify({
            "message": "Authentication successful",
            "token": token,
            "user": {"id": "usr_102030", "email": username}
        }), 200

    return jsonify({"error": "Invalid credentials"}), 401

@app.route('/api/v1/auth/verify', methods=['POST'])
def verify():
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return jsonify({"valid": False, "error": "Missing token"}), 401

    token = auth_header.split(' ')[1]
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return jsonify({"valid": True, "payload": payload}), 200
    except jwt.ExpiredSignatureError:
        return jsonify({"valid": False, "error": "Token expired"}), 401
    except jwt.InvalidTokenError:
        return jsonify({"valid": False, "error": "Invalid token"}), 401

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))
    app.run(host='0.0.0.0', port=port)
