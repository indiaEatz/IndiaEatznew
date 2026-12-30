
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity

from models import db, User
from apps.notifications import notification_services as services


notification_bp = Blueprint(
    "notifications",
    __name__,
    url_prefix="/api/notifications"
)


# CHECK SELLER AUTHENTICATION
def get_seller_id():

    try:
        user_id = int(get_jwt_identity())

        user = db.session.get(User, user_id)

        if not user or user.role != "seller":
            return None

        return user.id

    except (TypeError, ValueError):
        return None


# CONVERT NOTIFICATION TO JSON
def notification_to_dict(notification):

    return {
        "id": notification.id,
        "title": notification.title,
        "message": notification.message,
        "type": notification.type,
        "reference_id": notification.reference_id,
        "reference_type": notification.reference_type,
        "is_read": notification.is_read,
        "created_at": (
            notification.created_at.isoformat()
            if notification.created_at else None
        )
    }


# CONVERT SETTINGS TO JSON
def settings_to_dict(settings):

    return {
        "email_notifications": settings.email_notifications,
        "order_alerts": settings.order_alerts,
        "payment_alerts": settings.payment_alerts,
        "food_updates": settings.food_updates
    }


# 1. GET ALL NOTIFICATIONS
@notification_bp.route("/", methods=["GET"])
@jwt_required()
def get_notifications():

    seller_id = get_seller_id()

    if seller_id is None:
        return jsonify({
            "success": False,
            "message": "Seller access only"
        }), 403

    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 20, type=int)

    if page < 1 or per_page < 1 or per_page > 100:
        return jsonify({
            "success": False,
            "message": "Invalid pagination values"
        }), 400

    result = services.get_notifications(
        seller_id, page, per_page
    )

    return jsonify({
        "success": True,
        "total": result.total,
        "page": result.page,
        "per_page": result.per_page,
        "pages": result.pages,
        "unread_count": services.get_unread_count(seller_id),
        "notifications": [
            notification_to_dict(item)
            for item in result.items
        ]
    }), 200


# 2. GET UNREAD NOTIFICATIONS
@notification_bp.route("/unread", methods=["GET"])
@jwt_required()
def get_unread_notifications():

    seller_id = get_seller_id()

    if seller_id is None:
        return jsonify({
            "success": False,
            "message": "Seller access only"
        }), 403

    notifications = services.get_unread_notifications(seller_id)

    return jsonify({
        "success": True,
        "total": len(notifications),
        "notifications": [
            notification_to_dict(item)
            for item in notifications
        ]
    }), 200


# 3. GET UNREAD COUNT
@notification_bp.route("/count", methods=["GET"])
@jwt_required()
def get_unread_count():

    seller_id = get_seller_id()

    if seller_id is None:
        return jsonify({
            "success": False,
            "message": "Seller access only"
        }), 403

    return jsonify({
        "success": True,
        "unread_count": services.get_unread_count(seller_id)
    }), 200


# 4. MARK ONE NOTIFICATION AS READ
@notification_bp.route("/<int:notification_id>/read", methods=["PATCH"])
@jwt_required()
def mark_as_read(notification_id):

    seller_id = get_seller_id()

    if seller_id is None:
        return jsonify({
            "success": False,
            "message": "Seller access only"
        }), 403

    notification = services.mark_as_read(
        notification_id, seller_id
    )

    if not notification:
        return jsonify({
            "success": False,
            "message": "Notification not found"
        }), 404

    return jsonify({
        "success": True,
        "message": "Notification marked as read",
        "notification": notification_to_dict(notification)
    }), 200


# 5. MARK ALL NOTIFICATIONS AS READ
@notification_bp.route("/read-all", methods=["PATCH"])
@jwt_required()
def mark_all_as_read():

    seller_id = get_seller_id()

    if seller_id is None:
        return jsonify({
            "success": False,
            "message": "Seller access only"
        }), 403

    services.mark_all_as_read(seller_id)

    return jsonify({
        "success": True,
        "message": "All notifications marked as read"
    }), 200


# 6. DELETE ONE NOTIFICATION
@notification_bp.route("/<int:notification_id>", methods=["DELETE"])
@jwt_required()
def delete_notification(notification_id):

    seller_id = get_seller_id()

    if seller_id is None:
        return jsonify({
            "success": False,
            "message": "Seller access only"
        }), 403

    deleted = services.delete_notification(
        notification_id, seller_id
    )

    if not deleted:
        return jsonify({
            "success": False,
            "message": "Notification not found"
        }), 404

    return jsonify({
        "success": True,
        "message": "Notification deleted successfully"
    }), 200


# 7. CLEAR ALL NOTIFICATIONS
@notification_bp.route("/clear-all", methods=["DELETE"])
@jwt_required()
def clear_all_notifications():

    seller_id = get_seller_id()

    if seller_id is None:
        return jsonify({
            "success": False,
            "message": "Seller access only"
        }), 403

    services.clear_all_notifications(seller_id)

    return jsonify({
        "success": True,
        "message": "All notifications cleared"
    }), 200


# 8. GET NOTIFICATION SETTINGS
@notification_bp.route("/settings", methods=["GET"])
@jwt_required()
def get_notification_settings():

    seller_id = get_seller_id()

    if seller_id is None:
        return jsonify({
            "success": False,
            "message": "Seller access only"
        }), 403

    settings = services.get_notification_settings(seller_id)

    return jsonify({
        "success": True,
        "settings": settings_to_dict(settings)
    }), 200


# 9. UPDATE NOTIFICATION SETTINGS
@notification_bp.route("/settings", methods=["PUT"])
@jwt_required()
def update_notification_settings():

    seller_id = get_seller_id()

    if seller_id is None:
        return jsonify({
            "success": False,
            "message": "Seller access only"
        }), 403

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({
            "success": False,
            "message": "Valid JSON request body is required"
        }), 400

    allowed_fields = {
        "email_notifications",
        "order_alerts",
        "payment_alerts",
        "food_updates"
    }

    if not set(data.keys()).issubset(allowed_fields):
        return jsonify({
            "success": False,
            "message": "Invalid notification setting field"
        }), 400

    try:
        settings = services.update_notification_settings(
            seller_id, data
        )

        return jsonify({
            "success": True,
            "message": "Notification settings updated successfully",
            "settings": settings_to_dict(settings)
        }), 200

    except ValueError as error:
        return jsonify({
            "success": False,
            "message": str(error)
        }), 400

    except Exception:
        return jsonify({
            "success": False,
            "message": "Unable to update notification settings"
        }), 500
