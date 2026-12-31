
from sqlalchemy import text
from models import db


# =====================================
# SELLER DASHBOARD
# =====================================

def get_dashboard_stats(seller_id):

    query = text("""
        SELECT
            (SELECT COUNT(*)
             FROM products
             WHERE seller_id = :seller_id) AS total_products,

            COUNT(DISTINCT o.id) AS total_orders,

            COUNT(DISTINCT CASE
                WHEN o.order_status = 'Pending' THEN o.id
            END) AS pending_orders,

            COUNT(DISTINCT CASE
                WHEN o.order_status = 'Delivered' THEN o.id
            END) AS delivered_orders,

            COALESCE(SUM(CASE
                WHEN o.order_status = 'Delivered'
                THEN oi.subtotal
                ELSE 0
            END), 0) AS total_revenue

        FROM orders o
        JOIN order_items oi ON o.id = oi.order_id
        JOIN products p ON oi.product_id = p.id
        WHERE p.seller_id = :seller_id
    """)

    result = db.session.execute(
        query,
        {"seller_id": seller_id}
    ).mappings().first()

    return dict(result)


def get_recent_orders(seller_id):

    query = text("""
        SELECT
            o.id AS order_id,
            u.name AS customer_name,
            o.order_status,
            o.created_at,
            SUM(oi.subtotal) AS seller_order_total

        FROM orders o
        JOIN order_items oi ON o.id = oi.order_id
        JOIN products p ON oi.product_id = p.id
        JOIN users u ON o.user_id = u.id

        WHERE p.seller_id = :seller_id

        GROUP BY
            o.id, u.name, o.order_status, o.created_at

        ORDER BY o.created_at DESC
        LIMIT 5
    """)

    result = db.session.execute(
        query,
        {"seller_id": seller_id}
    ).mappings().all()

    return [dict(row) for row in result]


# =====================================
# SELLER ORDERS
# =====================================

# GET ALL ORDERS FOR SELLER

def get_seller_orders(seller_id):

    query = text("""
        SELECT
            o.id AS order_id,
            o.user_id,
            u.name AS customer_name,
            o.delivery_address,
            o.payment_method,
            o.payment_status,
            o.order_status,
            o.created_at,
            SUM(oi.subtotal) AS seller_order_total

        FROM orders o
        JOIN users u ON o.user_id = u.id
        JOIN order_items oi ON o.id = oi.order_id
        JOIN products p ON oi.product_id = p.id

        WHERE p.seller_id = :seller_id

        GROUP BY
            o.id, o.user_id, u.name, o.delivery_address,
            o.payment_method, o.payment_status,
            o.order_status, o.created_at

        ORDER BY o.created_at DESC
    """)

    result = db.session.execute(
        query,
        {"seller_id": seller_id}
    ).mappings().all()

    return [dict(row) for row in result]


# GET SINGLE ORDER DETAILS FOR SELLER

def get_seller_order_details(seller_id, order_id):

    order_query = text("""
        SELECT
            o.id AS order_id,
            o.user_id,
            u.name AS customer_name,
            o.delivery_address,
            o.payment_method,
            o.payment_status,
            o.order_status,
            o.created_at,
            SUM(oi.subtotal) AS seller_order_total

        FROM orders o
        JOIN users u ON o.user_id = u.id
        JOIN order_items oi ON o.id = oi.order_id
        JOIN products p ON oi.product_id = p.id

        WHERE p.seller_id = :seller_id
          AND o.id = :order_id

        GROUP BY
            o.id, o.user_id, u.name, o.delivery_address,
            o.payment_method, o.payment_status,
            o.order_status, o.created_at
    """)

    order = db.session.execute(
        order_query,
        {
            "seller_id": seller_id,
            "order_id": order_id
        }
    ).mappings().first()

    if not order:
        return None

    items_query = text("""
        SELECT
            p.id AS product_id,
            p.name AS product_name,
            oi.quantity,
            oi.price,
            oi.subtotal

        FROM order_items oi
        JOIN products p ON oi.product_id = p.id

        WHERE oi.order_id = :order_id
          AND p.seller_id = :seller_id
    """)

    items = db.session.execute(
        items_query,
        {
            "order_id": order_id,
            "seller_id": seller_id
        }
    ).mappings().all()

    return {
        "order": dict(order),
        "items": [dict(item) for item in items]
    }


# CHECK SELLER ORDER OWNERSHIP

def seller_has_order(seller_id, order_id):

    query = text("""
        SELECT o.id
        FROM orders o
        JOIN order_items oi ON o.id = oi.order_id
        JOIN products p ON oi.product_id = p.id

        WHERE o.id = :order_id
          AND p.seller_id = :seller_id

        LIMIT 1
    """)

    result = db.session.execute(
        query,
        {
            "seller_id": seller_id,
            "order_id": order_id
        }
    ).first()

    return result is not None


# UPDATE ORDER STATUS

def update_seller_order_status(order_id, status):

    query = text("""
        UPDATE orders
        SET order_status = :status
        WHERE id = :order_id
    """)

    db.session.execute(
        query,
        {
            "status": status,
            "order_id": order_id
        }
    )

    db.session.commit()


# =====================================
# SELLER REQUEST MANAGEMENT
# =====================================

def create_seller_request(
    user_id,
    business_name,
    business_address,
    description
):

    query = text("""
        INSERT INTO seller_requests
        (user_id, business_name, business_address, description, status)
        VALUES (
            :user_id,
            :business_name,
            :business_address,
            :description,
            'Pending'
        )
    """)

    result = db.session.execute(
        query,
        {
            "user_id": user_id,
            "business_name": business_name,
            "business_address": business_address,
            "description": description
        }
    )

    db.session.commit()

    return result.lastrowid


def get_seller_status(user_id):

    query = text("""
        SELECT *
        FROM seller_requests
        WHERE user_id = :user_id
        ORDER BY created_at DESC
    """)

    result = db.session.execute(
        query,
        {"user_id": user_id}
    ).mappings().all()

    return [dict(row) for row in result]


def get_all_seller_requests():

    query = text("""
        SELECT
            sr.*,
            u.name,
            u.email
        FROM seller_requests sr
        JOIN users u ON sr.user_id = u.id
        ORDER BY sr.created_at DESC
    """)

    result = db.session.execute(query).mappings().all()

    return [dict(row) for row in result]


def update_seller_status(request_id, status):

    query = text("""
        UPDATE seller_requests
        SET status = :status,
            reviewed_at = CURRENT_TIMESTAMP
        WHERE id = :request_id
    """)

    db.session.execute(
        query,
        {
            "status": status,
            "request_id": request_id
        }
    )

    if status == "Approved":

        user_query = text("""
            UPDATE users
            SET role = 'seller'
            WHERE id = (
                SELECT user_id
                FROM seller_requests
                WHERE id = :request_id
            )
        """)

        db.session.execute(
            user_query,
            {"request_id": request_id}
        )

    db.session.commit()
