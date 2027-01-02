
from apps.admin.admin_dao import get_dashboard_statistics
from apps.admin.admin_dao import get_all_products
from apps.admin.admin_dao import update_product_status
from apps.admin.admin_dao import get_all_orders

def dashboard_statistics_service():

    try:

        statistics = get_dashboard_statistics()

        return {
            "success": True,
            "message": "Dashboard statistics fetched successfully",
            "data": statistics
        }, 200

    except Exception as e:

        return {
            "success": False,
            "message": "Unable to fetch dashboard statistics",
            "error": str(e)
        }, 500


from apps.admin.admin_dao import get_all_users


def get_all_users_service(page=1, per_page=10, role=None, search=None):
    try:
        page = max(1, int(page))
        per_page = min(100, max(1, int(per_page)))

        users, total_users = get_all_users(
            page=page,
            per_page=per_page,
            role=role,
            search=search
        )

        return {
            "success": True,
            "message": "Users fetched successfully",
            "data": users,
            "pagination": {
                "page": page,
                "per_page": per_page,
                "total_users": total_users,
                "total_pages": (total_users + per_page - 1) // per_page
            }
        }, 200

    except ValueError:
        return {
            "success": False,
            "message": "Page and per_page must be valid numbers"
        }, 400

    except Exception:
        return {
            "success": False,
            "message": "Unable to fetch users"
        }, 500


def get_all_products_service(
    page=1,
    per_page=10,
    status=None,
    category=None,
    search=None
):
    try:
        page = max(1, int(page))
        per_page = min(100, max(1, int(per_page)))

        products, total_products = get_all_products(
            page=page,
            per_page=per_page,
            status=status,
            category=category,
            search=search
        )

        return {
            "success": True,
            "message": "Products fetched successfully",
            "data": products,
            "pagination": {
                "page": page,
                "per_page": per_page,
                "total_products": total_products,
                "total_pages": (
                    total_products + per_page - 1
                ) // per_page
            }
        }, 200

    except ValueError:
        return {
            "success": False,
            "message": "Page and per_page must be valid numbers"
        }, 400

    except Exception:
        return {
            "success": False,
            "message": "Unable to fetch products"
        }, 500


def update_product_status_service(product_id, new_status):

    try:
        updated = update_product_status(
            product_id,
            new_status
        )

        if not updated:
            return {
                "success": False,
                "message": "Product not found"
            }, 404

        return {
            "success": True,
            "message": f"Product {new_status} successfully"
        }, 200

    except Exception:
        from models import db
        db.session.rollback()

        return {
            "success": False,
            "message": "Unable to update product status"
        }, 500


def get_all_orders_service(
    page=1,
    per_page=10,
    status=None,
    search=None
):
    try:
        page = max(1, int(page))
        per_page = min(100, max(1, int(per_page)))

        orders, total_orders = get_all_orders(
            page=page,
            per_page=per_page,
            status=status,
            search=search
        )

        return {
            "success": True,
            "message": "Orders fetched successfully",
            "data": orders,
            "pagination": {
                "page": page,
                "per_page": per_page,
                "total_orders": total_orders,
                "total_pages": (
                    total_orders + per_page - 1
                ) // per_page
            }
        }, 200

    except ValueError:
        return {
            "success": False,
            "message": "Invalid pagination values"
        }, 400

    except Exception:
        return {
            "success": False,
            "message": "Unable to fetch orders"
        }, 500
