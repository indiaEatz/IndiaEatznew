
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from apps.payments import payment_services as services
from apps.payments.payment_model import Payment


payment_bp = Blueprint(
    "payments",
    __name__,
    url_prefix="/api/payments"
)


# CREATE PAYMENT ORDER
@payment_bp.route("/create-order", methods=["POST"])
@jwt_required()
def create_payment():

    try:
        user_id = int(get_jwt_identity())

        data = request.get_json() or {}
        order_id = data.get("order_id")

        if not order_id:
            return jsonify({
                "success": False,
                "message": "Order ID is required"
            }), 400

        try:
            order_id = int(order_id)
        except (ValueError, TypeError):
            return jsonify({
                "success": False,
                "message": "Invalid order ID"
            }), 400

        result = services.create_payment_order(
            order_id,
            user_id
        )

        return jsonify({
            "success": True,
            "message": "Payment order created successfully",
            "data": result
        }), 201

    except ValueError as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 400

    except Exception:
        return jsonify({
            "success": False,
            "message": "Unable to create payment order"
        }), 500


# VERIFY PAYMENT
@payment_bp.route("/verify", methods=["POST"])
@jwt_required()
def verify_payment():

    try:
        user_id = int(get_jwt_identity())
        data = request.get_json() or {}

        required_fields = [
            "razorpay_order_id",
            "razorpay_payment_id",
            "razorpay_signature"
        ]

        if not all(data.get(field) for field in required_fields):
            return jsonify({
                "success": False,
                "message": "All payment fields are required"
            }), 400

        result = services.verify_payment(
            data["razorpay_order_id"],
            data["razorpay_payment_id"],
            data["razorpay_signature"],
            user_id
        )

        return jsonify({
            "success": True,
            "message": "Payment verified successfully",
            "data": result
        }), 200

    except ValueError as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 400

    except Exception:
        return jsonify({
            "success": False,
            "message": "Payment verification failed"
        }), 500


# GET PAYMENT BY ID
@payment_bp.route("/<int:payment_id>", methods=["GET"])
@jwt_required()
def get_payment(payment_id):

    user_id = int(get_jwt_identity())

    payment = Payment.query.filter_by(
        id=payment_id,
        user_id=user_id
    ).first()

    if not payment:
        return jsonify({
            "success": False,
            "message": "Payment not found"
        }), 404

    return jsonify({
        "success": True,
        "data": payment.to_dict()
    }), 200


# GET PAYMENT BY ORDER ID
@payment_bp.route("/order/<int:order_id>", methods=["GET"])
@jwt_required()
def get_order_payment(order_id):

    user_id = int(get_jwt_identity())

    payment = Payment.query.filter_by(
        order_id=order_id,
        user_id=user_id
    ).order_by(Payment.id.desc()).first()

    if not payment:
        return jsonify({
            "success": False,
            "message": "Payment not found"
        }), 404

    return jsonify({
        "success": True,
        "data": payment.to_dict()
    }), 200
