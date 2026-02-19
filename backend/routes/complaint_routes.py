from flask import Blueprint, request, jsonify
from database import supabase
from utils.decorators import token_required

# ✅ Define Blueprint FIRST
complaint_bp = Blueprint("complaint", __name__)


# Create Complaint (Resident)
@complaint_bp.route("/api/complaint", methods=["POST"])
@token_required(role="resident")
def create_complaint():
    data = request.json

    user_id = request.user["user_id"]

    resident = supabase.table("residents") \
        .select("id") \
        .eq("user_id", user_id) \
        .single() \
        .execute()

    resident_id = resident.data["id"]

    supabase.table("complaints").insert({
        "resident_id": resident_id,
        "title": data["title"],
        "description": data["description"],
        "status": "open"
    }).execute()

    return jsonify({"message": "Complaint submitted"})
# Get All Complaints (Admin) with Filter + Search + Pagination
@complaint_bp.route("/api/complaints", methods=["GET"])
@token_required(role="admin")
def get_complaints():
    status = request.args.get("status")
    search = request.args.get("search")
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))

    query = supabase.table("complaints").select("*")

    # Filter by status
    if status:
        query = query.eq("status", status)

    # Search by title
    if search:
        query = query.ilike("title", f"%{search}%")

    # Pagination
    start = (page - 1) * limit
    end = start + limit - 1

    res = query.range(start, end).execute()

    return jsonify(res.data)



# Update Complaint Status (Admin)
@complaint_bp.route("/api/complaint/<id>", methods=["PUT"])
@token_required(role="admin")
def update_complaint(id):
    data = request.json

    supabase.table("complaints") \
        .update({"status": data["status"]}) \
        .eq("id", id) \
        .execute()

    return jsonify({"message": "Complaint updated"})

# Delete Complaint (Admin)
@complaint_bp.route("/api/complaint/<id>", methods=["DELETE"])
@token_required(role="admin")
def delete_complaint(id):

    supabase.table("complaints") \
        .delete() \
        .eq("id", id) \
        .execute()

    return jsonify({"message": "Complaint deleted successfully"})



# Get My Complaints (Resident)
@complaint_bp.route("/api/my-complaints", methods=["GET"])
@token_required(role="resident")
def get_my_complaints():
    user_id = request.user["user_id"]

    resident = supabase.table("residents") \
        .select("id") \
        .eq("user_id", user_id) \
        .single() \
        .execute()

    resident_id = resident.data["id"]

    res = supabase.table("complaints") \
        .select("*") \
        .eq("resident_id", resident_id) \
        .execute()

    return jsonify(res.data)
