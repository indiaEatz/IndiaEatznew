                                       
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from . import seller_services

seller_bp = Blueprint("seller", __name__)


def is_admin():
    return get_jwt().get("role") == "admin"


# 1. Apply for seller account
@seller_bp.route("/request", methods=["POST"])
@jwt_required()
def apply_seller():

    user_id = get_jwt_identity()
    data = request.get_json() or {}

    business_name = data.get("business_name")
    business_address = data.get("business_address")
    description = data.get("description")

    if not business_name or not business_address:
        return jsonify({
            "success": False,
            "message": "Business name and address are required"
        }), 400

    try:
        request_id = seller_services.create_seller_request(
            user_id,
            business_name,
            business_address,
            description
        )

        return jsonify({
            "success": True,
            "message": "Seller application submitted successfully",
            "request_id": request_id
        }), 201

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# 2. Check seller application status
@seller_bp.route("/status", methods=["GET"])
@jwt_required()
def seller_status():

    user_id = get_jwt_identity()

    requests = seller_services.get_seller_status(user_id)

    return jsonify({
        "success": True,
        "requests": requests
    }), 200


# 3. Admin gets all seller applications
@seller_bp.route("/requests", methods=["GET"])
@jwt_required()
def all_seller_requests():

    if not is_admin():
        return jsonify({
            "success": False,
            "message": "Admin access required"
        }), 403

    requests = seller_services.get_all_seller_requests()

    return jsonify({
        "success": True,
        "requests": requests
    }), 200


# 4. Admin approves seller
@seller_bp.route("/approve/<int:request_id>", methods=["PUT"])
@jwt_required()
def approve_seller(request_id):

    if not is_admin():
        return jsonify({
            "success": False,
            "message": "Admin access required"
        }), 403

    try:
        seller_services.update_seller_status(request_id, "Approved")

        return jsonify({
            "success": True,
            "message": "Seller approved successfully"
        }), 200

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# 5. Admin rejects seller
@seller_bp.route("/reject/<int:request_id>", methods=["PUT"])
@jwt_required()
def reject_seller(request_id):

    if not is_admin():
        return jsonify({
            "success": False,
            "message": "Admin access required"
        }), 403

    try:
        seller_services.update_seller_status(request_id, "Rejected")

        return jsonify({
            "success": True,
            "message": "Seller application rejected"
        }), 200

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500
