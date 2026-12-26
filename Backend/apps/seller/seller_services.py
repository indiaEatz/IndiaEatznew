
from . import seller_dao as dao


# =====================================
# SELLER REQUEST SERVICES
# =====================================

def create_seller_request(
    user_id,
    business_name,
    business_address,
    description
):

    request_id = dao.create_seller_request(
        user_id,
        business_name,
        business_address,
        description
    )

    return {
        "success": True,
        "message": "Seller request submitted successfully",
        "request_id": request_id
    }


def get_seller_status(user_id):

    requests = dao.get_seller_status(user_id)

    return {
        "success": True,
        "data": requests
    }


def get_all_seller_requests():

    requests = dao.get_all_seller_requests()

    return {
        "success": True,
        "data": requests
    }


def update_seller_status(request_id, status):

    if status not in ["Approved", "Rejected"]:
        return {
            "success": False,
            "message": "Invalid seller status"
        }, 400

    dao.update_seller_status(request_id, status)

    return {
        "success": True,
        "message": f"Seller request {status.lower()} successfully"
    }, 200


# =====================================
# SELLER DASHBOARD
# =====================================

def get_seller_dashboard(seller_id):

    stats = dao.get_dashboard_stats(seller_id)

    recent_orders = dao.get_recent_orders(seller_id)

    return {
        "success": True,
        "message": "Seller dashboard data fetched successfully",
        "statistics": stats,
        "recent_orders": recent_orders
    }


# =====================================
# SELLER ORDERS
# =====================================

def get_seller_orders(seller_id):

    orders = dao.get_seller_orders(seller_id)

    return {
        "success": True,
        "message": "Seller orders fetched successfully",
        "data": orders
    }


def get_seller_order_details(seller_id, order_id):

    order = dao.get_seller_order_details(
        seller_id,
        order_id
    )

    if not order:
        return {
            "success": False,
            "message": "Order not found for this seller"
        }, 404

    return {
        "success": True,
        "message": "Order details fetched successfully",
        "data": order
    }, 200


def update_seller_order_status(seller_id, order_id, status):

    allowed_statuses = [
        "Confirmed",
        "Preparing",
        "Shipped",
        "Delivered"
    ]

    if not status:
        return {
            "success": False,
            "message": "Status is required"
        }, 400

    if status not in allowed_statuses:
        return {
            "success": False,
            "message": "Invalid order status"
        }, 400

    if not dao.seller_has_order(seller_id, order_id):
        return {
            "success": False,
            "message": "Order not found for this seller"
        }, 404

    dao.update_seller_order_status(order_id, status)

    return {
        "success": True,
        "message": "Order status updated successfully",
        "order_id": order_id,
        "order_status": status
    }, 200
