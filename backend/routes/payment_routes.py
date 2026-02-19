from flask import Blueprint, request, jsonify
from database import supabase
from utils.decorators import token_required

payment_bp = Blueprint("payment", __name__)

# Create Payment
@payment_bp.route("/api/payment", methods=["POST"])
@token_required()
def create_payment():
    data = request.json

    # Insert payment
    supabase.table("payments").insert({
        "bill_id": data["bill_id"],
        "amount": data["amount"],
        "payment_mode": data["payment_mode"],
        "transaction_id": data.get("transaction_id")
    }).execute()

    # Update bill status to Paid
    supabase.table("maintenance_bills")\
        .update({"status": "paid"})\
        .eq("id", data["bill_id"])\
        .execute()

    return jsonify({"message": "Payment recorded successfully"})


# Get payments by bill
@payment_bp.route("/api/payment/<bill_id>", methods=["GET"])
@token_required()
def get_payments(bill_id):
    res = supabase.table("payments")\
        .select("*")\
        .eq("bill_id", bill_id)\
        .execute()

    return jsonify(res.data)
