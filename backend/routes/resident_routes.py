from flask import Blueprint, request, jsonify
from database import supabase
from utils.decorators import token_required

resident_bp = Blueprint("resident", __name__)

@resident_bp.route("/api/residents", methods=["GET"])
@token_required(role="admin")
def get_residents():
    res = supabase.table("residents").select("*").execute()
    return jsonify(res.data)


@resident_bp.route("/api/resident/<id>", methods=["PUT"])
@token_required(role="admin")
def update_resident(id):
    data = request.json
    supabase.table("residents").update(data).eq("id", id).execute()
    return jsonify({"message": "Updated"})
