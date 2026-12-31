import os
from flask import Blueprint, request, jsonify

from apps.auth.login.login_services import login_user

#login swagger
from flasgger import swag_from

from flasgger import swag_from

login_bp = Blueprint(
    "login",
    __name__,
    url_prefix="/api/users"
)


@login_bp.route("/login", methods=["POST"])
#swagger 
@swag_from(os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))),
    "docs",
    "auth",
    "login.yml"
))

def login():

    data = request.get_json(silent=True) or {}

    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not email or not password:
        return jsonify({
            "success": False,
            "message": "Email and password are required"
        }), 400

    try:

        result = login_user(email, password)

        if not result:
            return jsonify({
                "success": False,
                "message": "Invalid email or password"
            }), 401

        return jsonify({
            "success": True,
            "message": "Login successful",
            "token": result["token"],
            "access_token": result["token"],
            "userName": result["user"]["name"],
            "user": result["user"]
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "message": "Login failed. Please try again."
        }), 500