
from sqlalchemy import text
from models import db


# CHECK DUPLICATE EMAIL
def get_user_by_email(email):

    query = text("""
        SELECT id, email
        FROM users
        WHERE email = :email
        LIMIT 1
    """)

    result = db.session.execute(
        query,
        {"email": email}
    ).mappings().first()

    return result


# CHECK DUPLICATE PHONE
def get_user_by_phone(phone):

    query = text("""
        SELECT id, phone
        FROM users
        WHERE phone = :phone
        LIMIT 1
    """)

    result = db.session.execute(
        query,
        {"phone": phone}
    ).mappings().first()

    return result


# INSERT NEW USER
def create_user(name, email, phone, pincode, password_hash):

    query = text("""
        INSERT INTO users
        (
            name,
            email,
            phone,
            pincode,
            password_hash,
            role,
            created_at
        )
        VALUES
        (
            :name,
            :email,
            :phone,
            :pincode,
            :password_hash,
            :role,
            NOW()
        )
    """)

    result = db.session.execute(
        query,
        {
            "name": name,
            "email": email,
            "phone": phone,
            "pincode": pincode,
            "password_hash": password_hash,
            "role": "customer"
        }
    )

    db.session.commit()

    return result.lastrowid
