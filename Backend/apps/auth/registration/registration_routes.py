
from flask import request, jsonify

from apps.auth.auth_common import auth_bp
from apps.auth.registration.registration_services import register_user


# USER REGISTRATION API
@auth_bp.route("/register", methods=["POST"])
def registration():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "message": "Invalid JSON request"
        }), 400

    response, status_code = register_user(data)

    return jsonify(response), status_code
