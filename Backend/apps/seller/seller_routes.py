
from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    jwt_required,
    get_jwt,
    get_jwt_identity
)

from . import seller_services


seller_bp = Blueprint("seller", __name__)


# =====================================
# CHECK ADMIN
# =====================================

def is_admin():
    return get_jwt().get("role") == "admin"


# =====================================
# SELLER REQUEST APIs
# =====================================

# APPLY FOR SELLER ACCOUNT

@seller_bp.route("/request", methods=["POST"])
@jwt_required()
def apply_seller():

    data = request.get_json(silent=True) or {}

    business_name = data.get("business_name")
    business_address = data.get("business_address")
    description = data.get("description")

    if not business_name or not business_address:
        return jsonify({
            "success": False,
            "message": "Business name and address are required"
        }), 400

    user_id = get_jwt_identity()

    result = seller_services.create_seller_request(
        user_id,
        business_name,
        business_address,
        description
    )

    return jsonify(result), 201


# CHECK SELLER STATUS

@seller_bp.route("/status", methods=["GET"])
@jwt_required()
def seller_status():

    user_id = get_jwt_identity()

    result = seller_services.get_seller_status(user_id)

    return jsonify(result), 200


# GET ALL SELLER REQUESTS - ADMIN

@seller_bp.route("/requests", methods=["GET"])
@jwt_required()
def all_seller_requests():

    if not is_admin():
        return jsonify({
            "success": False,
            "message": "Admin access required"
        }), 403

    result = seller_services.get_all_seller_requests()

    return jsonify(result), 200


# APPROVE SELLER REQUEST - ADMIN

@seller_bp.route("/approve/<int:request_id>", methods=["PUT"])
@jwt_required()
def approve_seller(request_id):

    if not is_admin():
        return jsonify({
            "success": False,
            "message": "Admin access required"
        }), 403

    result, status_code = seller_services.update_seller_status(
        request_id,
        "Approved"
    )

    return jsonify(result), status_code


# REJECT SELLER REQUEST - ADMIN

@seller_bp.route("/reject/<int:request_id>", methods=["PUT"])
@jwt_required()
def reject_seller(request_id):

    if not is_admin():
        return jsonify({
            "success": False,
            "message": "Admin access required"
        }), 403

    result, status_code = seller_services.update_seller_status(
        request_id,
        "Rejected"
    )

    return jsonify(result), status_code


# =====================================
# SELLER DASHBOARD API
# =====================================

@seller_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def seller_dashboard():

    if get_jwt().get("role") != "seller":
        return jsonify({
            "success": False,
            "message": "Seller access required"
        }), 403

    seller_id = get_jwt_identity()

    result = seller_services.get_seller_dashboard(seller_id)

    return jsonify(result), 200


# =====================================
# SELLER ORDERS APIs
# =====================================

# GET ALL SELLER ORDERS

@seller_bp.route("/orders", methods=["GET"])
@jwt_required()
def seller_orders():

    if get_jwt().get("role") != "seller":
        return jsonify({
            "success": False,
            "message": "Seller access required"
        }), 403

    seller_id = get_jwt_identity()

    result = seller_services.get_seller_orders(seller_id)

    return jsonify(result), 200


# GET SINGLE SELLER ORDER

@seller_bp.route("/orders/<int:order_id>", methods=["GET"])
@jwt_required()
def seller_order_details(order_id):

    if get_jwt().get("role") != "seller":
        return jsonify({
            "success": False,
            "message": "Seller access required"
        }), 403

    seller_id = get_jwt_identity()

    result, status_code = seller_services.get_seller_order_details(
        seller_id,
        order_id
    )

    return jsonify(result), status_code


# UPDATE SELLER ORDER STATUS

@seller_bp.route("/orders/<int:order_id>/status", methods=["PUT"])
@jwt_required()
def update_seller_order_status(order_id):

    if get_jwt().get("role") != "seller":
        return jsonify({
            "success": False,
            "message": "Seller access required"
        }), 403

    data = request.get_json(silent=True) or {}

    status = data.get("status")

    seller_id = get_jwt_identity()

    result, status_code = seller_services.update_seller_order_status(
        seller_id,
        order_id,
        status
    )

    return jsonify(result), status_code
