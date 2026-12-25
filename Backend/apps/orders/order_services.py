
from models import db


# 1. PLACE ORDER
def place_order(user_id, delivery_address, payment_method="COD"):

    try:
        # Get customer's cart
        cart_query = """
            SELECT id FROM carts
            WHERE user_id = :user_id
            ORDER BY id DESC LIMIT 1
        """

        cart = db.session.execute(
            db.text(cart_query),
            {"user_id": user_id}
        ).mappings().first()

        if not cart:
            return {"success": False, "message": "Cart not found"}

        # Get cart items
        items_query = """
            SELECT ci.product_id, ci.quantity,
                   p.name, p.price, p.stock
            FROM cart_items ci
            JOIN products p ON ci.product_id = p.id
            WHERE ci.cart_id = :cart_id
        """

        items = db.session.execute(
            db.text(items_query),
            {"cart_id": cart["id"]}
        ).mappings().all()

        if not items:
            return {"success": False, "message": "Cart is empty"}

        total_amount = 0

        # Validate stock and calculate total
        for item in items:
            if item["quantity"] <= 0:
                return {"success": False, "message": "Invalid quantity"}

            if item["stock"] < item["quantity"]:
                return {
                    "success": False,
                    "message": f"Insufficient stock for {item['name']}"
                }

            total_amount += item["price"] * item["quantity"]

        # Insert order
        order_query = """
            INSERT INTO orders
            (user_id, total_amount, delivery_address,
             payment_method, payment_status, order_status)
            VALUES
            (:user_id, :total_amount, :delivery_address,
             :payment_method, 'Pending', 'Pending')
        """

        result = db.session.execute(
            db.text(order_query),
            {
                "user_id": user_id,
                "total_amount": total_amount,
                "delivery_address": delivery_address,
                "payment_method": payment_method
            }
        )

        order_id = result.lastrowid

        # Insert order items and reduce stock
        for item in items:

            subtotal = item["price"] * item["quantity"]

            item_query = """
                INSERT INTO order_items
                (order_id, product_id, quantity, price, subtotal)
                VALUES
                (:order_id, :product_id, :quantity, :price, :subtotal)
            """

            db.session.execute(
                db.text(item_query),
                {
                    "order_id": order_id,
                    "product_id": item["product_id"],
                    "quantity": item["quantity"],
                    "price": item["price"],
                    "subtotal": subtotal
                }
            )

            stock_query = """
                UPDATE products
                SET stock = stock - :quantity
                WHERE id = :product_id
                AND stock >= :quantity
            """

            stock_result = db.session.execute(
                db.text(stock_query),
                {
                    "quantity": item["quantity"],
                    "product_id": item["product_id"]
                }
            )

            if stock_result.rowcount != 1:
                raise ValueError(
                    f"Stock unavailable for {item['name']}"
                )

        # Clear cart
        clear_cart_query = """
            DELETE FROM cart_items
            WHERE cart_id = :cart_id
        """

        db.session.execute(
            db.text(clear_cart_query),
            {"cart_id": cart["id"]}
        )

        db.session.commit()

        return {
            "success": True,
            "message": "Order placed successfully",
            "order_id": order_id,
            "total_amount": float(total_amount)
        }

    except Exception as e:
        db.session.rollback()
        return {"success": False, "message": str(e)}


# 2. GET ALL ORDERS
def get_all_orders():

    query = """
        SELECT *
        FROM orders
        ORDER BY id DESC
    """

    result = db.session.execute(db.text(query))

    return result.mappings().all()


# 3. GET USER ORDERS
def get_user_orders(user_id):

    query = """
        SELECT *
        FROM orders
        WHERE user_id = :user_id
        ORDER BY id DESC
    """

    result = db.session.execute(
        db.text(query),
        {"user_id": user_id}
    )

    return result.mappings().all()


# 4. GET ORDER DETAILS
def get_order_details(order_id, user_id=None):

    if user_id is None:
        query = """
            SELECT * FROM orders
            WHERE id = :order_id
        """
        params = {"order_id": order_id}
    else:
        query = """
            SELECT * FROM orders
            WHERE id = :order_id AND user_id = :user_id
        """
        params = {
            "order_id": order_id,
            "user_id": user_id
        }

    order = db.session.execute(
        db.text(query), params
    ).mappings().first()

    if not order:
        return None

    items_query = """
        SELECT oi.*, p.name AS product_name
        FROM order_items oi
        JOIN products p ON oi.product_id = p.id
        WHERE oi.order_id = :order_id
    """

    items = db.session.execute(
        db.text(items_query),
        {"order_id": order_id}
    ).mappings().all()

    return {
        "order": dict(order),
        "items": [dict(item) for item in items]
    }


# 5. UPDATE ORDER STATUS
def update_order_status(order_id, status):

    allowed_statuses = [
        "Pending",
        "Confirmed",
        "Preparing",
        "Shipped",
        "Delivered",
        "Cancelled"
    ]

    if status not in allowed_statuses:
        return {
            "success": False,
            "message": "Invalid order status"
        }

    query = """
        UPDATE orders
        SET order_status = :status
        WHERE id = :order_id
        AND order_status != 'Cancelled'
    """

    result = db.session.execute(
        db.text(query),
        {"status": status, "order_id": order_id}
    )

    if result.rowcount == 0:
        db.session.rollback()
        return {
            "success": False,
            "message": "Order not found or already cancelled"
        }

    db.session.commit()

    return {
        "success": True,
        "message": "Order status updated successfully"
    }


# 6. CANCEL ORDER
def cancel_order(order_id, user_id):

    try:
        order_query = """
            SELECT id, order_status
            FROM orders
            WHERE id = :order_id
            AND user_id = :user_id
            FOR UPDATE
        """

        order = db.session.execute(
            db.text(order_query),
            {"order_id": order_id, "user_id": user_id}
        ).mappings().first()

        if not order:
            return {
                "success": False,
                "message": "Order not found"
            }

        if order["order_status"] not in ["Pending", "Confirmed"]:
            return {
                "success": False,
                "message": "This order cannot be cancelled"
            }

        items_query = """
            SELECT product_id, quantity
            FROM order_items
            WHERE order_id = :order_id
        """

        items = db.session.execute(
            db.text(items_query),
            {"order_id": order_id}
        ).mappings().all()

        # Restore product stock
        for item in items:
            stock_query = """
                UPDATE products
                SET stock = stock + :quantity
                WHERE id = :product_id
            """

            db.session.execute(
                db.text(stock_query),
                {
                    "quantity": item["quantity"],
                    "product_id": item["product_id"]
                }
            )

        cancel_query = """
            UPDATE orders
            SET order_status = 'Cancelled'
            WHERE id = :order_id
        """

        db.session.execute(
            db.text(cancel_query),
            {"order_id": order_id}
        )

        db.session.commit()

        return {
            "success": True,
            "message": "Order cancelled successfully"
        }

    except Exception as e:
        db.session.rollback()
        return {
            "success": False,
            "message": str(e)
        }

