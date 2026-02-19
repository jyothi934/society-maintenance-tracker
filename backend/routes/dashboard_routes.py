from flask import Blueprint, jsonify
from database import supabase
from utils.decorators import token_required

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/api/admin/dashboard", methods=["GET"])
@token_required(role="admin")
def admin_dashboard():

    total_residents = supabase.table("residents").select("*", count="exact").execute().count
    total_complaints = supabase.table("complaints").select("*", count="exact").execute().count
    open_complaints = supabase.table("complaints").select("*", count="exact").eq("status", "open").execute().count
    paid_bills = supabase.table("maintenance_bills").select("*", count="exact").eq("status", "paid").execute().count
    pending_bills = supabase.table("maintenance_bills").select("*", count="exact").eq("status", "pending").execute().count

    return jsonify({
        "total_residents": total_residents,
        "total_complaints": total_complaints,
        "open_complaints": open_complaints,
        "paid_bills": paid_bills,
        "pending_bills": pending_bills
    })
