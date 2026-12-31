
from sqlalchemy import text
from models import db


def get_dashboard_statistics():

    total_users = db.session.execute(
        text("SELECT COUNT(*) FROM users")
    ).scalar()

    total_customers = db.session.execute(
        text("""
            SELECT COUNT(*)
            FROM users
            WHERE role = 'customer'
        """)
    ).scalar()

    total_sellers = db.session.execute(
        text("""
            SELECT COUNT(*)
            FROM users
            WHERE role = 'seller'
        """)
    ).scalar()

    total_products = db.session.execute(
        text("SELECT COUNT(*) FROM products")
    ).scalar()

    total_orders = db.session.execute(
        text("SELECT COUNT(*) FROM orders")
    ).scalar()

    return {
        "total_users": total_users,
        "total_customers": total_customers,
        "total_sellers": total_sellers,
        "total_products": total_products,
        "total_orders": total_orders
    }


from sqlalchemy import text
from models import db


def get_all_users(page=1, per_page=10, role=None, search=None):
    conditions = []
    params = {
        "limit": per_page,
        "offset": (page - 1) * per_page
    }

    if role:
        conditions.append("role = :role")
        params["role"] = role

    if search:
        conditions.append(
            "(name LIKE :search OR email LIKE :search OR phone LIKE :search)"
        )
        params["search"] = f"%{search}%"

    where_clause = ""

    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    count_query = text(f"""
        SELECT COUNT(*)
        FROM users
        {where_clause}
    """)

    users_query = text(f"""
        SELECT id, name, email, phone, role, created_at
        FROM users
        {where_clause}
        ORDER BY id DESC
        LIMIT :limit OFFSET :offset
    """)

    total_users = db.session.execute(
        count_query, params
    ).scalar()

    users = db.session.execute(
        users_query, params
    ).mappings().all()

    return [dict(user) for user in users], total_users


def get_all_products(page=1, per_page=10, status=None,
                     category=None, search=None):

    conditions = []
    params = {
        "limit": per_page,
        "offset": (page - 1) * per_page
    }

    if status:
        conditions.append("status = :status")
        params["status"] = status

    if category:
        conditions.append("category = :category")
        params["category"] = category

    if search:
        conditions.append(
            "(name LIKE :search OR category LIKE :search)"
        )
        params["search"] = f"%{search}%"

    where_clause = ""

    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    count_query = text(f"""
        SELECT COUNT(*)
        FROM products
        {where_clause}
    """)

    products_query = text(f"""
        SELECT
            id,
            name,
            description,
            price,
            category,
            image_url,
            seller_id,
            status,
            created_at,
            stock
        FROM products
        {where_clause}
        ORDER BY id DESC
        LIMIT :limit OFFSET :offset
    """)

    total_products = db.session.execute(
        count_query, params
    ).scalar()

    products = db.session.execute(
        products_query, params
    ).mappings().all()

    return [dict(product) for product in products], total_products


def update_product_status(product_id, new_status):

    product = db.session.execute(
        text("""
            SELECT id
            FROM products
            WHERE id = :product_id
        """),
        {"product_id": product_id}
    ).first()

    if not product:
        return False

    db.session.execute(
        text("""
            UPDATE products
            SET status = :status
            WHERE id = :product_id
        """),
        {
            "status": new_status,
            "product_id": product_id
        }
    )

    db.session.commit()
    return True


def get_all_orders(page=1, per_page=10, status=None, search=None):

    conditions = []
    params = {
        "limit": per_page,
        "offset": (page - 1) * per_page
    }

    if status:
        conditions.append("o.order_status = :status")
        params["status"] = status

    if search:
        conditions.append("""
            (
                CAST(o.id AS CHAR) LIKE :search
                OR u.name LIKE :search
                OR u.email LIKE :search
            )
        """)
        params["search"] = f"%{search}%"

    where_clause = ""

    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    count_query = text(f"""
        SELECT COUNT(*)
        FROM orders o
        JOIN users u ON u.id = o.user_id
        {where_clause}
    """)

    total_orders = db.session.execute(
        count_query, params
    ).scalar()

    orders_query = text(f"""
        SELECT
            o.id AS order_id,
            o.user_id,
            u.name AS customer_name,
            u.email AS customer_email,
            u.phone AS customer_phone,
            o.total_amount,
            o.delivery_address,
            o.payment_method,
            o.payment_status,
            o.order_status,
            o.created_at,
            oi.id AS item_id,
            oi.product_id,
            p.name AS product_name,
            oi.quantity,
            oi.price,
            oi.subtotal

        FROM (
            SELECT o.*
            FROM orders o
            JOIN users u ON u.id = o.user_id
            {where_clause}
            ORDER BY o.id DESC
            LIMIT :limit OFFSET :offset
        ) AS o

        JOIN users u ON u.id = o.user_id
        LEFT JOIN order_items oi ON oi.order_id = o.id
        LEFT JOIN products p ON p.id = oi.product_id

        ORDER BY o.id DESC, oi.id ASC
    """)

    rows = db.session.execute(
        orders_query, params
    ).mappings().all()

    orders = {}

    for row in rows:
        order_id = row["order_id"]

        if order_id not in orders:
            orders[order_id] = {
                "id": order_id,
                "user_id": row["user_id"],
                "customer_name": row["customer_name"],
                "customer_email": row["customer_email"],
                "customer_phone": row["customer_phone"],
                "total_amount": row["total_amount"],
                "delivery_address": row["delivery_address"],
                "payment_method": row["payment_method"],
                "payment_status": row["payment_status"],
                "order_status": row["order_status"],
                "created_at": row["created_at"],
                "items": []
            }

        if row["item_id"] is not None:
            orders[order_id]["items"].append({
                "item_id": row["item_id"],
                "product_id": row["product_id"],
                "product_name": row["product_name"],
                "quantity": row["quantity"],
                "price": row["price"],
                "subtotal": row["subtotal"]
            })

    return list(orders.values()), total_orders
