
from flask import Blueprint

from apps.admin.admin_auth import admin_required
from apps.admin.admin_services import dashboard_statistics_service


from flask import Blueprint, request
from apps.admin.admin_services import (
    dashboard_statistics_service,
    get_all_users_service,
    get_all_products_service,
    update_product_status_service,
    get_all_orders_service
)

admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/api/admin"
)


@admin_bp.route("/dashboard", methods=["GET"])
@admin_required
def dashboard_statistics():

    response, status_code = dashboard_statistics_service()

    return response, status_code


@admin_bp.route("/users", methods=["GET"])
@admin_required
def get_all_users():

    page = request.args.get("page", 1)
    per_page = request.args.get("per_page", 10)
    role = request.args.get("role")
    search = request.args.get("search")

    response, status_code = get_all_users_service(
        page=page,
        per_page=per_page,
        role=role,
        search=search
    )

    return response, status_code


@admin_bp.route("/products", methods=["GET"])
@admin_required
def get_all_products():

    page = request.args.get("page", 1)
    per_page = request.args.get("per_page", 10)
    status = request.args.get("status")
    category = request.args.get("category")
    search = request.args.get("search")

    response, status_code = get_all_products_service(
        page=page,
        per_page=per_page,
        status=status,
        category=category,
        search=search
    )

    return response, status_code


@admin_bp.route(
    "/products/<int:product_id>/approve",
    methods=["PUT"]
)
@admin_required
def approve_product(product_id):

    response, status_code = update_product_status_service(
        product_id,
        "approved"
    )

    return response, status_code


@admin_bp.route(
    "/products/<int:product_id>/reject",
    methods=["PUT"]
)
@admin_required
def reject_product(product_id):

    response, status_code = update_product_status_service(
        product_id,
        "rejected"
    )

    return response, status_code


@admin_bp.route("/orders", methods=["GET"])
@admin_required
def get_all_orders():

    page = request.args.get("page", 1)
    per_page = request.args.get("per_page", 10)
    status = request.args.get("status")
    search = request.args.get("search")

    response, status_code = get_all_orders_service(
        page=page,
        per_page=per_page,
        status=status,
        search=search
    )

    return response, status_code
