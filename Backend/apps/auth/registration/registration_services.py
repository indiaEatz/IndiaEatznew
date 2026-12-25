
from email_validator import validate_email, EmailNotValidError
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from apps.auth.auth_common import bcrypt
from models import db

from apps.auth.registration.registration_dao import (
    get_user_by_email,
    get_user_by_phone,
    create_user
)


# EMAIL VALIDATION
def validate_user_email(email):

    try:
        result = validate_email(
            email,
            check_deliverability=False
        )
        return result.normalized

    except EmailNotValidError:
        return None


# PASSWORD VALIDATION
def validate_password(password):

    if len(password) < 8:
        return False

    if not any(c.isupper() for c in password):
        return False

    if not any(c.islower() for c in password):
        return False

    if not any(c.isdigit() for c in password):
        return False

    if not any(not c.isalnum() for c in password):
        return False

    return True


# REGISTRATION BUSINESS LOGIC
def register_user(data):

    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    password = data.get("password") or ""
    phone = (data.get("phone") or "").strip() or None
    pincode = (data.get("pincode") or "").strip()

    # REQUIRED FIELDS
    if not name or not email or not password:
        return {
            "success": False,
            "message": "Name, email and password are required"
        }, 400

    if len(name) > 100:
        return {
            "success": False,
            "message": "Name must not exceed 100 characters"
        }, 400

    # EMAIL VALIDATION
    email = validate_user_email(email)

    if not email:
        return {
            "success": False,
            "message": "Please enter a valid email address"
        }, 400

    # PASSWORD VALIDATION
    if not validate_password(password):
        return {
            "success": False,
            "message": (
                "Password must contain at least 8 characters, "
                "one uppercase letter, one lowercase letter, "
                "one number and one special character"
            )
        }, 400

    # PHONE VALIDATION
    if phone:

        if not phone.isdigit() or len(phone) != 10:
            return {
                "success": False,
                "message": "Phone must contain exactly 10 digits"
            }, 400

    # PINCODE VALIDATION
    if pincode and (
        not pincode.isdigit() or len(pincode) != 6
    ):
        return {
            "success": False,
            "message": "Pincode must contain exactly 6 digits"
        }, 400

    try:

        # CHECK DUPLICATE EMAIL
        if get_user_by_email(email):
            return {
                "success": False,
                "message": "Email already registered"
            }, 409

        # CHECK DUPLICATE PHONE
        if phone and get_user_by_phone(phone):
            return {
                "success": False,
                "message": "Phone number already registered"
            }, 409

        # ENCRYPT PASSWORD
        password_hash = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")

        # SAVE USER USING DAO QUERY
        user_id = create_user(
            name=name,
            email=email,
            phone=phone,
            pincode=pincode or None,
            password_hash=password_hash
        )

        return {
            "success": True,
            "message": "Registration successful",
            "user": {
                "id": user_id,
                "name": name,
                "email": email,
                "phone": phone,
                "pincode": pincode or None,
                "role": "customer"
            }
        }, 201

    except IntegrityError:

        db.session.rollback()

        return {
            "success": False,
            "message": "Email or phone number already registered"
        }, 409

    except SQLAlchemyError:

        db.session.rollback()

        return {
            "success": False,
            "message": "Database error occurred"
        }, 500
