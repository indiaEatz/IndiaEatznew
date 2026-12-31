from sqlalchemy import text
from flask_bcrypt import check_password_hash, generate_password_hash

from models import db


# GET USER PROFILE
def get_user_profile(user_id):

    query = text("""
        SELECT id, name, email, phone, pincode,
               role, created_at
        FROM users
        WHERE id = :user_id
    """)

    result = db.session.execute(
        query,
        {"user_id": user_id}
    ).mappings().first()

    if result is None:
        return None

    profile = dict(result)

    if profile.get("created_at"):
        profile["created_at"] = str(profile["created_at"])

    return profile


# UPDATE USER PROFILE
def update_user_profile(user_id, name, phone, pincode):

    query = text("""
        UPDATE users
        SET name = :name,
            phone = :phone,
            pincode = :pincode
        WHERE id = :user_id
    """)

    db.session.execute(query, {
        "user_id": user_id,
        "name": name,
        "phone": phone,
        "pincode": pincode
    })

    db.session.commit()

    return get_user_profile(user_id)


# CHANGE USER PASSWORD
def change_user_password(user_id, old_password, new_password):

    query = text("""
        SELECT password_hash
        FROM users
        WHERE id = :user_id
    """)

    result = db.session.execute(
        query,
        {"user_id": user_id}
    ).mappings().first()

    if result is None:
        return "user_not_found"

    if not check_password_hash(
        result["password_hash"], old_password
    ):
        return "incorrect_password"

    hashed_password = generate_password_hash(
        new_password
    ).decode("utf-8")

    update_query = text("""
        UPDATE users
        SET password_hash = :password_hash
        WHERE id = :user_id
    """)

    db.session.execute(update_query, {
        "password_hash": hashed_password,
        "user_id": user_id
    })

    db.session.commit()

    return "success"

def update_user_profile(user_id, name, phone, pincode):
    query = text("""
        UPDATE users
        SET name = :name,
            phone = :phone,
            pincode = :pincode
        WHERE id = :user_id
    """)

    db.session.execute(query, {
        "user_id": user_id,
        "name": name,
        "phone": phone,
        "pincode": pincode
    })

    db.session.commit()
    return get_user_profile(user_id)