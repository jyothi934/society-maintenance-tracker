from flask import Blueprint, jsonify
from database import supabase
from utils.decorators import token_required
from datetime import datetime

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/api/admin/analytics", methods=["GET"])
@token_required(role="admin")
def admin_analytics():

    # Complaints by status
    open_count = supabase.table("complaints") \
        .select("*", count="exact") \
        .eq("status", "open") \
        .execute()

    closed_count = supabase.table("complaints") \
        .select("*", count="exact") \
        .eq("status", "closed") \
        .execute()

    # Total revenue
    payments = supabase.table("payments") \
        .select("amount") \
        .execute()

    total_revenue = sum([p["amount"] for p in payments.data]) if payments.data else 0

    # Monthly complaints
    current_month = datetime.now().month

    complaints = supabase.table("complaints") \
        .select("created_at") \
        .execute()

    monthly_complaints = len([
        c for c in complaints.data
        if datetime.fromisoformat(c["created_at"]).month == current_month
    ])

    return jsonify({
        "complaints_by_status": {
            "open": open_count.count,
            "closed": closed_count.count
        },
        "total_revenue": total_revenue,
        "monthly_complaints": monthly_complaints
    })
# Chart Data API (Admin)
@admin_bp.route("/api/admin/chart-data", methods=["GET"])
@token_required(role="admin")
def chart_data():

    complaints = supabase.table("complaints") \
        .select("created_at") \
        .execute()

    payments = supabase.table("payments") \
        .select("amount, created_at") \
        .execute()

    # Initialize 12 months
    monthly_complaints = {i: 0 for i in range(1, 13)}
    monthly_revenue = {i: 0 for i in range(1, 13)}

    # Count complaints per month
    for c in complaints.data:
        month = datetime.fromisoformat(c["created_at"]).month
        monthly_complaints[month] += 1

    # Sum revenue per month
    for p in payments.data:
        month = datetime.fromisoformat(p["created_at"]).month
        monthly_revenue[month] += p["amount"]

    return jsonify({
        "monthly_complaints": monthly_complaints,
        "monthly_revenue": monthly_revenue
    })
from flask import Response
import csv
import io

@admin_bp.route("/api/admin/export-complaints", methods=["GET"])
@token_required(role="admin")
def export_complaints():

    complaints = supabase.table("complaints").select("*").execute()

    output = io.StringIO()
    writer = csv.writer(output)

    # Header
    writer.writerow(["ID", "Title", "Description", "Status", "Created At"])

    # Rows
    for c in complaints.data:
        writer.writerow([
            c["id"],
            c["title"],
            c["description"],
            c["status"],
            c["created_at"]
        ])

    output.seek(0)

    return Response(
        output,
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=complaints.csv"}
    )
