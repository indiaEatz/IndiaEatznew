
from flask import Blueprint, request, jsonify

from apps.cart.cart_services import (
    add_to_cart,
    get_cart,
    update_quantity,
    remove_item
)

cart_bp = Blueprint("cart", __name__, url_prefix="/api/cart")


# POST: Add item to cart
@cart_bp.route("/add", methods=["POST"])
def add_cart_item():

    data = request.get_json()

    user_id = data.get("user_id")
    product_id = data.get("product_id")
    quantity = data.get("quantity", 1)

    if not user_id or not product_id or quantity < 1:
        return jsonify({
            "success": False,
            "message": "Invalid cart information"
        }), 400

    item = add_to_cart(user_id, product_id, quantity)

    return jsonify({
        "success": True,
        "message": "Item added to cart successfully",
        "item_id": item.id,
        "quantity": item.quantity
    }), 201


# GET: View cart
@cart_bp.route("/<int:user_id>", methods=["GET"])
def view_cart(user_id):

    items = get_cart(user_id)

    return jsonify({
        "success": True,
        "data": [
            {
                "id": item.id,
                "product_id": item.product_id,
                "quantity": item.quantity
            }
            for item in items
        ]
    }), 200


# PUT: Update quantity
@cart_bp.route("/update/<int:item_id>", methods=["PUT"])
def update_cart_item(item_id):

    data = request.get_json()
    quantity = data.get("quantity")

    if not isinstance(quantity, int) or quantity < 1:
        return jsonify({
            "success": False,
            "message": "Quantity must be at least 1"
        }), 400

    item = update_quantity(item_id, quantity)

    if not item:
        return jsonify({
            "success": False,
            "message": "Cart item not found"
        }), 404

    return jsonify({
        "success": True,
        "message": "Cart quantity updated successfully"
    }), 200


# DELETE: Remove item
@cart_bp.route("/remove/<int:item_id>", methods=["DELETE"])
def delete_cart_item(item_id):

    result = remove_item(item_id)

    if not result:
        return jsonify({
            "success": False,
            "message": "Cart item not found"
        }), 404

    return jsonify({
        "success": True,
        "message": "Item removed from cart"
    }), 200
