
from models import db
from sqlalchemy import text


def create_seller_request(user_id, business_name, business_address, description):

    query = text("""
        INSERT INTO seller_requests
        (user_id, business_name, business_address, description, status)
        VALUES (:user_id, :business_name, :business_address, :description, 'Pending')
    """)

    result = db.session.execute(query, {
        "user_id": user_id,
        "business_name": business_name,
        "business_address": business_address,
        "description": description
    })

    db.session.commit()

    return result.lastrowid


def get_seller_status(user_id):

    query = text("""
        SELECT * FROM seller_requests
        WHERE user_id = :user_id
        ORDER BY created_at DESC
    """)

    result = db.session.execute(query, {
        "user_id": user_id
    })

    return [dict(row) for row in result.mappings().all()]


def get_all_seller_requests():

    query = text("""
        SELECT sr.*, u.name, u.email
        FROM seller_requests sr
        JOIN users u ON sr.user_id = u.id
        ORDER BY sr.created_at DESC
    """)

    result = db.session.execute(query)

    return [dict(row) for row in result.mappings().all()]


def update_seller_status(request_id, status):

    query = text("""
        UPDATE seller_requests
        SET status = :status, reviewed_at = CURRENT_TIMESTAMP
        WHERE id = :request_id
    """)

    db.session.execute(query, {
        "status": status,
        "request_id": request_id
    })

    if status == "Approved":
        user_query = text("""
            UPDATE users
            SET role = 'seller'
            WHERE id = (
                SELECT user_id FROM seller_requests WHERE id = :request_id
            )
        """)

        db.session.execute(user_query, {
            "request_id": request_id
        })

    db.session.commit()
