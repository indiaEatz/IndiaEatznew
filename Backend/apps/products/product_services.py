
from sqlalchemy.exc import SQLAlchemyError

from models import Product
from apps.products import product_dao


# ADD PRODUCT SERVICE
def add_product_service(user_id, data):

    user = product_dao.get_user(user_id)

    if not user:
        return {"message": "User not found"}, 404

    if user.role != "seller":
        return {"message": "Only sellers can add products"}, 403

    name = (data.get("name") or "").strip()
    description = (data.get("description") or "").strip()
    category = (data.get("category") or "").strip()
    image_url = (data.get("image_url") or "").strip()

    price = data.get("price")
    stock = data.get("stock", 0)

    if not name or not category or price is None:
        return {
            "message": "Name, category and price are required"
        }, 400

    try:
        if isinstance(price, bool):
            raise ValueError

        price = float(price)

        if price <= 0:
            raise ValueError

    except (ValueError, TypeError):
        return {"message": "Price must be a positive number"}, 400

    if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
        return {
            "message": "Stock must be a non-negative integer"
        }, 400

    if len(name) > 150 or len(category) > 100:
        return {"message": "Name or category is too long"}, 400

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

        product_dao.add_product_to_db(product)

        return {
            "message": "Product submitted successfully. Waiting for admin approval.",
            "product": product.to_dict()
        }, 201

    except SQLAlchemyError:
        product_dao.rollback_db()

        return {"message": "Database error occurred"}, 500


# GET MY PRODUCTS SERVICE
def get_my_products_service(user_id):

    user = product_dao.get_user(user_id)

    if not user:
        return {"message": "User not found"}, 404

    if user.role != "seller":
        return {
            "message": "Only sellers can view their products"
        }, 403

    try:
        products = product_dao.get_products_by_seller(user.id)

        return {
            "message": "Seller products fetched successfully",
            "total_products": len(products),
            "products": [p.to_dict() for p in products]
        }, 200

    except SQLAlchemyError:
        product_dao.rollback_db()
        return {"message": "Database error occurred"}, 500


# GET PRODUCT BY ID SERVICE
def get_product_by_id_service(product_id):

    product = product_dao.get_product(product_id)

    if not product:
        return {"message": "Product not found"}, 404

    return {
        "message": "Product fetched successfully",
        "product": product.to_dict()
    }, 200


# UPDATE PRODUCT SERVICE
def update_product_service(user_id, product_id, data):

    user = product_dao.get_user(user_id)

    if not user:
        return {"message": "User not found"}, 404

    if user.role != "seller":
        return {
            "message": "Only sellers can update products"
        }, 403

    product = product_dao.get_product(product_id)

    if not product:
        return {"message": "Product not found"}, 404

    if product.seller_id != user.id:
        return {
            "message": "You can update only your own products"
        }, 403

    if not isinstance(data, dict) or not data:
        return {
            "message": "Please provide product details to update"
        }, 400

    allowed_fields = {
        "name", "description", "price",
        "category", "image_url", "stock"
    }

    invalid_fields = set(data.keys()) - allowed_fields

    if invalid_fields:
        return {
            "message": "Invalid fields",
            "fields": list(invalid_fields)
        }, 400

    if "name" in data:
        name = data["name"]

        if not isinstance(name, str) or not name.strip():
            return {"message": "Invalid product name"}, 400

        if len(name.strip()) > 150:
            return {"message": "Product name is too long"}, 400

        product.name = name.strip()

    if "description" in data:
        description = data["description"]

        if description is not None and not isinstance(description, str):
            return {"message": "Invalid description"}, 400

        product.description = description.strip() if description else None

    if "price" in data:
        price = data["price"]

        try:
            if isinstance(price, bool):
                raise ValueError

            price = float(price)

            if price <= 0:
                raise ValueError

        except (ValueError, TypeError):
            return {"message": "Price must be a positive number"}, 400

        product.price = price

    if "category" in data:
        category = data["category"]

        if not isinstance(category, str) or not category.strip():
            return {"message": "Invalid category"}, 400

        if len(category.strip()) > 100:
            return {"message": "Category is too long"}, 400

        product.category = category.strip()

    if "image_url" in data:
        image_url = data["image_url"]

        if image_url is not None and not isinstance(image_url, str):
            return {"message": "Invalid image URL"}, 400

        if image_url and len(image_url) > 255:
            return {"message": "Image URL is too long"}, 400

        product.image_url = image_url.strip() if image_url else None

    if "stock" in data:
        stock = data["stock"]

        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            return {
                "message": "Stock must be a non-negative integer"
            }, 400

        product.stock = stock

    if product.status == "approved":
        product.status = "pending"

    try:
        product_dao.update_product_in_db()

        return {
            "message": "Product updated successfully",
            "product": product.to_dict()
        }, 200

    except SQLAlchemyError:
        product_dao.rollback_db()
        return {"message": "Database error occurred"}, 500


# DELETE PRODUCT SERVICE
def delete_product_service(user_id, product_id):

    user = product_dao.get_user(user_id)

    if not user or user.role != "seller":
        return {
            "message": "Only sellers can delete products"
        }, 403

    product = product_dao.get_product(product_id)

    if not product:
        return {"message": "Product not found"}, 404

    if product.seller_id != user.id:
        return {
            "message": "You cannot delete another seller's product"
        }, 403

    try:
        product_dao.delete_product_from_db(product)

        return {
            "message": "Product deleted successfully"
        }, 200

    except SQLAlchemyError:
        product_dao.rollback_db()

        return {
            "message": "Database error while deleting product"
        }, 500

# SEARCH PRODUCTS SERVICE
def search_products_service(name=None, category=None):

    try:
        products = product_dao.search_products(
            name=name,
            category=category
        )

        return {
            "message": "Products fetched successfully",
            "total_products": len(products),
            "products": [
                product.to_dict() for product in products
            ]
        }, 200

    except SQLAlchemyError:
        product_dao.rollback_db()

        return {
            "message": "Database error occurred"
        }, 500

        # GET ALL APPROVED PRODUCTS SERVICE changed by suraj
def get_all_products_service():

    try:
        products = product_dao.get_all_approved_products()

        return {
            "message": "Products fetched successfully",
            "total_products": len(products),
            "products": [
                product.to_dict() for product in products
            ]
        }, 200

    except SQLAlchemyError:
        product_dao.rollback_db()

        return {
            "message": "Database error occurred"
        }, 500