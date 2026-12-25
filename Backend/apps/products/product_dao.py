
from models import db, User, Product


# GET USER BY ID
def get_user(user_id):
    return db.session.get(User, user_id)


# ADD PRODUCT
def add_product_to_db(product):
    db.session.add(product)
    db.session.commit()
    return product


# GET SELLER PRODUCTS
def get_products_by_seller(seller_id):
    return Product.query.filter_by(
        seller_id=seller_id
    ).order_by(
        Product.created_at.desc()
    ).all()


# GET PRODUCT BY ID
def get_product(product_id):
    return db.session.get(Product, product_id)


# UPDATE PRODUCT
def update_product_in_db():
    db.session.commit()


# DELETE PRODUCT
def delete_product_from_db(product):
    db.session.delete(product)
    db.session.commit()


# ROLLBACK DATABASE
def rollback_db():
    db.session.rollback()

# GET ALL / SEARCH PRODUCTS
def search_products(name=None, category=None):

    query = Product.query.filter_by(status="approved")

    if name:
        query = query.filter(
            Product.name.ilike(f"%{name}%")
        )

    if category:
        query = query.filter(
            Product.category.ilike(f"%{category}%")
        )

    return query.order_by(
        Product.created_at.desc()
    ).all()


# SEARCH PRODUCTS QUERY
def search_products(name=None, category=None):

    query = Product.query.filter_by(status="approved")

    if name:
        query = query.filter(
            Product.name.ilike(f"%{name}%")
        )

    if category:
        query = query.filter(
            Product.category.ilike(f"%{category}%")
        )

    return query.order_by(
        Product.created_at.desc()
    ).all()
