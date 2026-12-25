
from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy.exc import SQLAlchemyError

from models import db, User, Product


product_bp = Blueprint(
    "products",
    __name__,
    url_prefix="/api/products"
)


# ADD PRODUCT API
@product_bp.route("/", methods=["POST"])
@jwt_required()
def add_product():

    data = request.get_json(silent=True) or {}

    # Get logged-in user
    user_id = int(get_jwt_identity())
    user = db.session.get(User, user_id)

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    # Check seller role
    if user.role != "seller":
        return jsonify({
            "message": "Only sellers can add products"
        }), 403

    # Get product details
    name = (data.get("name") or "").strip()
    description = (data.get("description") or "").strip()
    category = (data.get("category") or "").strip()
    image_url = (data.get("image_url") or "").strip()

    price = data.get("price")
    stock = data.get("stock", 0)

    # Validate required fields
    if not name or not category or price is None:
        return jsonify({
            "message": "Name, category and price are required"
        }), 400

    # Validate price
    try:
        price = float(price)
        if price <= 0:
            raise ValueError
    except (ValueError, TypeError):
        return jsonify({
            "message": "Price must be a positive number"
        }), 400

    # Validate stock
    if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
        return jsonify({
            "message": "Stock must be a non-negative integer"
        }), 400

    if len(name) > 150 or len(category) > 100:
        return jsonify({
            "message": "Name or category is too long"
        }), 400

    try:
        product = Product(
            name=name,
            description=description,
            price=price,
            category=category,
            image_url=image_url or None,
            stock=stock,
            status="pending",
            seller_id=user.id
        )

        db.session.add(product)
        db.session.commit()

        return jsonify({
            "message": "Product submitted successfully. Waiting for admin approval.",
            "product": product.to_dict()
        }), 201

    except SQLAlchemyError:
        db.session.rollback()

        return jsonify({
            "message": "Database error occurred"
        }), 500

# GET MY PRODUCTS API
@product_bp.route("/my-products", methods=["GET"])
@jwt_required()
def get_my_products():

    # Get logged-in user
    user_id = int(get_jwt_identity())
    user = db.session.get(User, user_id)

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    # Only sellers can access this API
    if user.role != "seller":
        return jsonify({
            "message": "Only sellers can view their products"
        }), 403

    try:
        # Fetch products belonging to this seller
        products = Product.query.filter_by(
            seller_id=user.id
        ).order_by(
            Product.created_at.desc()
        ).all()

        return jsonify({
            "message": "Seller products fetched successfully",
            "total_products": len(products),
            "products": [
                product.to_dict() for product in products
            ]
        }), 200

    except Exception as e:
     db.session.rollback()

    print("ACTUAL DATABASE ERROR:", repr(e))

    import traceback
    traceback.print_exc()

    return jsonify({
        "message": "Database error occurred",
        "error": str(e)
    }), 500

# GET PRODUCT BY ID API
@product_bp.route("/<int:product_id>", methods=["GET"])
def get_product_by_id(product_id):

    product = db.session.get(Product, product_id)

    if not product:
        return jsonify({
            "message": "Product not found"
        }), 404

    return jsonify({
        "message": "Product fetched successfully",
        "product": product.to_dict()
    }), 200


# UPDATE PRODUCT API
@product_bp.route("/<int:product_id>", methods=["PATCH"])
@jwt_required()
def update_product(product_id):

    # Get logged-in user
    user_id = int(get_jwt_identity())
    user = db.session.get(User, user_id)

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    # Only sellers can update products
    if user.role != "seller":
        return jsonify({
            "message": "Only sellers can update products"
        }), 403

    # Find product
    product = db.session.get(Product, product_id)

    if not product:
        return jsonify({
            "message": "Product not found"
        }), 404

    # Check product ownership
    if product.seller_id != user.id:
        return jsonify({
            "message": "You can update only your own products"
        }), 403

    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({
            "message": "Please provide product details to update"
        }), 400

    # Sellers cannot update these fields
    allowed_fields = {
        "name", "description", "price",
        "category", "image_url", "stock"
    }

    invalid_fields = set(data.keys()) - allowed_fields

    if invalid_fields:
        return jsonify({
            "message": "Invalid fields",
            "fields": list(invalid_fields)
        }), 400

    # Validate and update name
    if "name" in data:
        name = data["name"]

        if not isinstance(name, str) or not name.strip():
            return jsonify({"message": "Invalid product name"}), 400

        if len(name.strip()) > 150:
            return jsonify({"message": "Product name is too long"}), 400

        product.name = name.strip()

    # Update description
    if "description" in data:
        description = data["description"]

        if description is not None and not isinstance(description, str):
            return jsonify({"message": "Invalid description"}), 400

        product.description = description.strip() if description else None

    # Validate and update price
    if "price" in data:
        price = data["price"]

        if isinstance(price, bool):
            return jsonify({"message": "Price must be a positive number"}), 400

        try:
            price = float(price)
            if price <= 0:
                raise ValueError
        except (ValueError, TypeError):
            return jsonify({"message": "Price must be a positive number"}), 400

        product.price = price

    # Update category
    if "category" in data:
        category = data["category"]

        if not isinstance(category, str) or not category.strip():
            return jsonify({"message": "Invalid category"}), 400

        if len(category.strip()) > 100:
            return jsonify({"message": "Category is too long"}), 400

        product.category = category.strip()

    # Update image URL
    if "image_url" in data:
        image_url = data["image_url"]

        if image_url is not None and not isinstance(image_url, str):
            return jsonify({"message": "Invalid image URL"}), 400

        if image_url and len(image_url) > 255:
            return jsonify({"message": "Image URL is too long"}), 400

        product.image_url = image_url.strip() if image_url else None

    # Update stock
    if "stock" in data:
        stock = data["stock"]

        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            return jsonify({
                "message": "Stock must be a non-negative integer"
            }), 400

        product.stock = stock

    # Require admin approval again if an approved product is edited
    if product.status == "approved":
        product.status = "pending"

    try:
        db.session.commit()

        return jsonify({
            "message": "Product updated successfully",
            "product": product.to_dict()
        }), 200

    except SQLAlchemyError:
        db.session.rollback()

        return jsonify({
            "message": "Database error occurred"
        }), 500

# delete the product
@product_bp.route("/<int:product_id>", methods=["DELETE"])
@jwt_required()
def delete_product(product_id):

    user_id = get_jwt_identity()

    user = db.session.get(User, int(user_id))

    if not user or user.role != "seller":
        return jsonify({"message": "Only sellers can delete products"}), 403

    product = db.session.get(Product, product_id)

    if not product:
        return jsonify({"message": "Product not found"}), 404

    if product.seller_id != user.id:
        return jsonify({"message": "You cannot delete another seller's product"}), 403

    try:
        db.session.delete(product)
        db.session.commit()

        return jsonify({
            "message": "Product deleted successfully"
        }), 200

    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({
            "message": "Database error while deleting product"
        }), 500
