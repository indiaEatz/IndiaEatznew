from flask_jwt_extended import create_access_token

from apps.auth.auth_common import bcrypt
from apps.auth.login.login_dao import get_user_by_email


def login_user(email, password):

    # Find user from database
    user = get_user_by_email(email)

    if not user:
        return None

    # Verify password
    if not bcrypt.check_password_hash(
        user["password_hash"],
        password
    ):
        return None

    # Generate JWT token
    token = create_access_token(
        identity=str(user["id"]),
        additional_claims={
            "role": user["role"]
        }
    )

    return {
        "token": token,
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "phone": user["phone"],
            "role": user["role"],
            "pincode": user["pincode"]
        }
    }