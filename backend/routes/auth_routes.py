from flask import Blueprint, request, jsonify
from database import supabase
import bcrypt
from utils.jwt_handler import generate_token

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/api/register", methods=["POST"])
def register():
    data = request.json
    hashed_pw = bcrypt.hashpw(data["password"].encode(), bcrypt.gensalt())

    response = supabase.table("users").insert({
        "name": data["name"],
        "email": data["email"],
        "password": hashed_pw.decode(),
        "role": data["role"]
    }).execute()

    return jsonify({"message": "User registered"})


@auth_bp.route("/api/login", methods=["POST"])
def login():
    data = request.json
    user = supabase.table("users").select("*").eq("email", data["email"]).execute()

    if not user.data:
        return jsonify({"error": "User not found"}), 404

    user = user.data[0]

    if bcrypt.checkpw(data["password"].encode(), user["password"].encode()):
        token = generate_token(user)
        return jsonify({"token": token})

    return jsonify({"error": "Invalid password"}), 401
