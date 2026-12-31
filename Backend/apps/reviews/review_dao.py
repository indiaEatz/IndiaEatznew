from sqlalchemy import text
from models import db


def fetch_one(sql, params=None):
    row = db.session.execute(
        text(sql), params or {}
    ).mappings().first()
    return dict(row) if row else None


def fetch_all(sql, params=None):
    rows = db.session.execute(
        text(sql), params or {}
    ).mappings().all()
    return [dict(row) for row in rows]


def execute(sql, params=None):
    return db.session.execute(text(sql), params or {})


def get_product(product_id):
    return fetch_one(
        "SELECT id FROM products WHERE id = :id",
        {"id": product_id}
    )


def get_review(review_id):
    return fetch_one(
        "SELECT * FROM reviews WHERE id = :id",
        {"id": review_id}
    )


def add_review(user_id, product_id, rating, comment):
    result = execute("""
        INSERT INTO reviews
            (user_id, product_id, rating, comment)
        VALUES (:user_id, :product_id, :rating, :comment)
    """, {
        "user_id": user_id,
        "product_id": product_id,
        "rating": rating,
        "comment": comment
    })
    review_id = result.lastrowid
    db.session.commit()
    return review_id


def product_reviews(product_id):
    return fetch_all("""
        SELECT * FROM reviews
        WHERE product_id = :id
        ORDER BY created_at DESC
    """, {"id": product_id})


def my_reviews(user_id):
    return fetch_all("""
        SELECT * FROM reviews
        WHERE user_id = :id
        ORDER BY created_at DESC
    """, {"id": user_id})


def update_review(review_id, user_id, rating, comment):
    execute("""
        UPDATE reviews
        SET rating = :rating, comment = :comment
        WHERE id = :id AND user_id = :user_id
    """, {
        "id": review_id,
        "user_id": user_id,
        "rating": rating,
        "comment": comment
    })
    db.session.commit()


def delete_review(review_id, user_id):
    execute("""
        DELETE FROM reviews
        WHERE id = :id AND user_id = :user_id
    """, {"id": review_id, "user_id": user_id})
    db.session.commit()


def add_report(review_id, reporter_id, reason):
    result = execute("""
        INSERT INTO review_reports
            (review_id, reporter_id, reason)
        VALUES (:review_id, :reporter_id, :reason)
    """, {
        "review_id": review_id,
        "reporter_id": reporter_id,
        "reason": reason
    })
    report_id = result.lastrowid
    db.session.commit()
    return report_id


def get_reports():
    return fetch_all("""
        SELECT rr.*, r.comment, r.rating, r.product_id
        FROM review_reports rr
        JOIN reviews r ON r.id = rr.review_id
        ORDER BY rr.created_at DESC
    """)


def update_report(report_id, status):
    result = execute("""
        UPDATE review_reports
        SET status = :status
        WHERE id = :id
    """, {"id": report_id, "status": status})
    db.session.commit()
    return result.rowcount

def has_verified_purchase(user_id, product_id):
    query = """
        SELECT 1
        FROM orders o
        JOIN order_items oi ON o.id = oi.order_id
        WHERE o.user_id = :user_id
        AND oi.product_id = :product_id
        AND o.order_status = 'Delivered'
        LIMIT 1
    """

    result = db.session.execute(
        db.text(query),
        {
            "user_id": user_id,
            "product_id": product_id
        }
    ).first()

    return result is not None