from flask import Blueprint, request, jsonify

from apps.auth.login.login_services import login_user


login_bp = Blueprint(
    "login",
    __name__,
    url_prefix="/api/users"
)


@login_bp.route("/login", methods=["POST"])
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