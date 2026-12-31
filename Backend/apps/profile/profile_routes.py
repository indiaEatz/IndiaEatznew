import re

from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)
from sqlalchemy.exc import IntegrityError

from models import db
from apps.profile import profile_services
from apps.profile.profile_services import update_user_profile
from apps.profile.profile_services import change_user_password

profile_bp = Blueprint(
    "profile",
    __name__,
    url_prefix="/api/users"
)


# 1. GET USER PROFILE
@profile_bp.route("/profile", methods=["GET"])
@jwt_required()
def get_profile():

    user_id = get_jwt_identity()

    profile = profile_services.get_user_profile(user_id)

    if profile is None:
        return jsonify({
            "success": False,
            "message": "User not found"
        }), 404

    return jsonify({
        "success": True,
        "message": "Profile fetched successfully",
        "user": profile
    }), 200


# 2. UPDATE USER PROFILE
@profile_bp.route("/profile", methods=["PUT"])
@jwt_required()
def update_profile():

    user_id = get_jwt_identity()

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({
            "success": False,
            "message": "Valid JSON data is required"
        }), 400

    profile = profile_services.get_user_profile(user_id)

    if profile is None:
        return jsonify({
            "success": False,
            "message": "User not found"
        }), 404

    allowed_fields = {"name", "phone", "pincode"}

    if not set(data).issubset(allowed_fields):
        return jsonify({
            "success": False,
            "message": "Only name, phone and pincode can be updated"
        }), 400

    name = data.get("name", profile["name"])
    phone = data.get("phone", profile["phone"])
    pincode = data.get("pincode", profile["pincode"])

    if not isinstance(name, str) or not name.strip():
        return jsonify({
            "success": False,
            "message": "Name is required"
        }), 400

    if not isinstance(phone, str) or not re.fullmatch(
        r"[0-9]{10}", phone
    ):
        return jsonify({
            "success": False,
            "message": "Phone must contain 10 digits"
        }), 400

    if pincode is not None:
        pincode = str(pincode)

        if not re.fullmatch(r"[0-9]{6}", pincode):
            return jsonify({
                "success": False,
                "message": "Pincode must contain 6 digits"
            }), 400

    try:
        updated_profile = (
            profile_services.update_user_profile(
                user_id,
                name.strip(),
                phone,
                pincode
            )
        )

        return jsonify({
            "success": True,
            "message": "Profile updated successfully",
            "user": updated_profile
        }), 200

    except IntegrityError:
        db.session.rollback()

        return jsonify({
            "success": False,
            "message": "Phone number already exists or data violates a database constraint"
        }), 409


# 3. CHANGE PASSWORD
@profile_bp.route("/change-password", methods=["PUT"])
@jwt_required()
def change_password():

    user_id = get_jwt_identity()

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "message": "Valid JSON data is required"
        }), 400

    old_password = data.get("old_password")
    new_password = data.get("new_password")

    if not isinstance(old_password, str) or not old_password:
        return jsonify({
            "success": False,
            "message": "Old password is required"
        }), 400

    if not isinstance(new_password, str) or not (
        len(new_password) >= 8
        and re.search(r"[A-Z]", new_password)
        and re.search(r"[a-z]", new_password)
        and re.search(r"[0-9]", new_password)
        and re.search(r"[^A-Za-z0-9\s]", new_password)
        and len(new_password.encode("utf-8")) <= 72
    ):
        return jsonify({
            "success": False,
            "message": (
                "New password must have at least 8 characters, "
                "uppercase, lowercase, number and special character "
                "and must not exceed 72 bytes"
            )
        }), 400

    if old_password == new_password:
        return jsonify({
            "success": False,
            "message": "New password must be different"
        }), 400

    result = profile_services.change_user_password(
        user_id,
        old_password,
        new_password
    )

    if result == "user_not_found":
        return jsonify({
            "success": False,
            "message": "User not found"
        }), 404

    if result == "incorrect_password":
        return jsonify({
            "success": False,
            "message": "Incorrect old password"
        }), 400

    return jsonify({
        "success": True,
        "message": "Password changed successfully"
    }), 200

