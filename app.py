from flask import Flask, request, jsonify
import jwt
import datetime
import os

app = Flask(__name__)

SECRET_KEY = os.getenv("JWT_SECRET")
if not SECRET_KEY or len(SECRET_KEY) < 32:
    raise RuntimeError("JWT_SECRET missing or too short")

users = {
    "admin": "admin123",
    "user": "user123"
}

def generate_token(username):
    now = datetime.datetime.utcnow()
    payload = {
        "user": username,
        "role": "admin" if username == "admin" else "user",
        "iat": now,
        "exp": now + datetime.timedelta(minutes=15)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

def get_token_from_header():
    auth = request.headers.get("Authorization", "")
    if auth.lower().startswith("bearer "):
        return auth.split(" ", 1)[1]
    return auth if auth else None

def decode_token(token):
    return jwt.decode(
        token,
        SECRET_KEY,
        algorithms=["HS256"],
        options={"require": ["exp", "iat"]}
    )

@app.route("/login", methods=["POST"])
def login():
    data = request.json or {}
    if users.get(data.get("username")) == data.get("password"):
        return jsonify({"token": generate_token(data["username"])})
    return jsonify({"error": "Invalid credentials"}), 401

@app.route("/admin", methods=["GET"])
def admin():
    token = get_token_from_header()
    if not token:
        return jsonify({"error": "Token missing"}), 401
    try:
        decoded = decode_token(token)
    except jwt.ExpiredSignatureError:
        return jsonify({"error": "Token expired"}), 401
    except jwt.InvalidTokenError:
        return jsonify({"error": "Invalid token"}), 401
    if decoded.get("role") == "admin":
        return jsonify({"message": "Welcome Admin!"})
    return jsonify({"error": "Access denied"}), 403

if __name__ == "__main__":
    app.run(debug=True)
