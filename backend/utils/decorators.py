from functools import wraps
from flask import request, jsonify
from utils.jwt_handler import decode_token

def token_required(role=None):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            token = request.headers.get("Authorization")
            if not token:
                return jsonify({"error": "Token missing"}), 401

            try:
                token = token.split(" ")[1]
                data = decode_token(token)

                if role and data["role"] != role:
                    return jsonify({"error": "Unauthorized"}), 403

                request.user = data   # ✅ ADD THIS LINE

            except:
                return jsonify({"error": "Invalid token"}), 401

            return f(*args, **kwargs)
        return wrapper
    return decorator
