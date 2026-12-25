from apps.cart.cart_model import Cart, CartItem
from models import db


# Add item to cart
def add_to_cart(user_id, product_id, quantity):

    cart = Cart.query.filter_by(user_id=user_id).first()

    if not cart:
        cart = Cart(user_id=user_id)
        db.session.add(cart)
        db.session.flush()

    item = CartItem.query.filter_by(
        cart_id=cart.id,
        product_id=product_id
    ).first()

    if item:
        item.quantity += quantity
    else:
        item = CartItem(
            cart_id=cart.id,
            product_id=product_id,
            quantity=quantity
        )
        db.session.add(item)

    db.session.commit()

    return item


# Get cart items
def get_cart(user_id):

    cart = Cart.query.filter_by(user_id=user_id).first()

    if not cart:
        return []

    return CartItem.query.filter_by(cart_id=cart.id).all()


# Update quantity
def update_quantity(item_id, quantity):

    item = CartItem.query.get(item_id)

    if not item:
        return None

    item.quantity = quantity
    db.session.commit()

    return item


# Remove item
def remove_item(item_id):

    item = CartItem.query.get(item_id)

    if not item:
        return False

    db.session.delete(item)
    db.session.commit()

    return True
