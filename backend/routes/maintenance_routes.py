from flask import Blueprint, request, jsonify
from database import supabase
from utils.decorators import token_required

maintenance_bp = Blueprint("maintenance", __name__)

@maintenance_bp.route("/api/maintenance", methods=["POST"])
@token_required(role="admin")
def create_plan():
    data = request.json
    supabase.table("maintenance_plans").insert(data).execute()
    return jsonify({"message": "Maintenance created"})


@maintenance_bp.route("/api/maintenance", methods=["GET"])
@token_required()
def get_plans():
    res = supabase.table("maintenance_plans").select("*").execute()
    return jsonify(res.data)
