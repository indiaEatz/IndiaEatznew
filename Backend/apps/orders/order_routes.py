
from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity,
    get_jwt
)

from . import order_services

order_bp = Blueprint("orders", __name__)


# Check admin permission
def is_admin():
    return get_jwt().get("role") == "admin"


# 1. PLACE ORDER
@order_bp.route("/place", methods=["POST"])
@jwt_required()
def place_order():
    user_id = get_jwt_identity()
    print("DEBUG USER ID:", user_id)

    data = request.get_json(silent=True) or {}

    delivery_address = data.get("delivery_address")
    payment_method = data.get("payment_method", "COD")

    if not delivery_address or not delivery_address.strip():
        return jsonify({
            "success": False,
            "message": "Delivery address is required"
        }), 400

    result = order_services.place_order(
        user_id,
        delivery_address,
        payment_method
    )

    return jsonify(result), 201 if result.get("success") else 400


# 2. GET ALL ORDERS (ADMIN)
@order_bp.route("/", methods=["GET"])
@jwt_required()
def get_all_orders():
    if not is_admin():
        return jsonify({
            "success": False,
            "message": "Admin access required"
        }), 403

    orders = order_services.get_all_orders()

    return jsonify({
        "success": True,
        "orders": [dict(order) for order in orders]
    }), 200


# 3. GET LOGGED-IN USER ORDERS
@order_bp.route("/user", methods=["GET"])
@jwt_required()
def get_user_orders():
    user_id = get_jwt_identity()

    orders = order_services.get_user_orders(user_id)

    return jsonify({
        "success": True,
        "orders": [dict(order) for order in orders]
    }), 200


# 4. GET ORDER DETAILS
@order_bp.route("/<int:order_id>", methods=["GET"])
@jwt_required()
def get_order_details(order_id):
    user_id = get_jwt_identity()

    if is_admin():
        order = order_services.get_order_details(order_id)
    else:
        order = order_services.get_order_details(order_id, user_id)

    if not order:
        return jsonify({
            "success": False,
            "message": "Order not found"
        }), 404

    return jsonify({
        "success": True,
        "order": order
    }), 200


# 5. UPDATE ORDER STATUS (ADMIN)
@order_bp.route("/<int:order_id>/status", methods=["PUT"])
@jwt_required()
def update_order_status(order_id):
    if not is_admin():
        return jsonify({
            "success": False,
            "message": "Admin access required"
        }), 403

    data = request.get_json(silent=True) or {}
    status = data.get("status")

    if not status:
        return jsonify({
            "success": False,
            "message": "Order status is required"
        }), 400

    result = order_services.update_order_status(order_id, status)

    return jsonify(result), 200 if result.get("success") else 400


# 6. CANCEL ORDER
@order_bp.route("/<int:order_id>/cancel", methods=["PUT"])
@jwt_required()
def cancel_order_route(order_id):
    user_id = get_jwt_identity()

    result = order_services.cancel_order(order_id, user_id)

    return jsonify(result), 200 if result.get("success") else 400
