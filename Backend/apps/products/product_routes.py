
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from apps.products import product_services


product_bp = Blueprint(
    "products",
    __name__,
    url_prefix="/api/products"
)
# GET ALL APPROVED PRODUCTS API by suraj
@product_bp.route("/", methods=["GET"])
def get_all_products():

    result, status_code = product_services.get_all_products_service()

    return jsonify(result), status_code

# ADD PRODUCT API
@product_bp.route("/", methods=["POST"])
@jwt_required()
def add_product():

    data = request.get_json(silent=True) or {}

    result, status_code = product_services.add_product_service(
        int(get_jwt_identity()),
        data
    )

    return jsonify(result), status_code


# GET MY PRODUCTS API
@product_bp.route("/my-products", methods=["GET"])
@jwt_required()
def get_my_products():

    result, status_code = product_services.get_my_products_service(
        int(get_jwt_identity())
    )

    return jsonify(result), status_code


# GET PRODUCT BY ID API
@product_bp.route("/<int:product_id>", methods=["GET"])
def get_product_by_id(product_id):

    result, status_code = product_services.get_product_by_id_service(
        product_id
    )

    return jsonify(result), status_code


# UPDATE PRODUCT API
@product_bp.route("/<int:product_id>", methods=["PATCH"])
@jwt_required()
def update_product(product_id):

    data = request.get_json(silent=True)

    result, status_code = product_services.update_product_service(
        int(get_jwt_identity()),
        product_id,
        data
    )

    return jsonify(result), status_code


# DELETE PRODUCT API
@product_bp.route("/<int:product_id>", methods=["DELETE"])
@jwt_required()
def delete_product(product_id):

    result, status_code = product_services.delete_product_service(
        int(get_jwt_identity()),
        product_id
    )

    return jsonify(result), status_code

# SEARCH PRODUCTS API
@product_bp.route("/search", methods=["GET"])
def search_products():

    name = request.args.get("name", "").strip()
    category = request.args.get("category", "").strip()

    result, status_code = product_services.search_products_service(
        name=name or None,
        category=category or None
    )

    return jsonify(result), status_code