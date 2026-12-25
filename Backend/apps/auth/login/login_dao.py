from sqlalchemy import text
from models import db


def get_user_by_email(email):

    query = text("""
        SELECT
            id,
            name,
            email,
            phone,
            password_hash,
            role,
            pincode
        FROM users
        WHERE email = :email
        LIMIT 1
    """)

    result = db.session.execute(
        query,
        {"email": email}
    )

    return result.mappings().first()