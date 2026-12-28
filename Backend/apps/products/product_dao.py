from models import db, User, Product
# GET ALL / SEARCH APPROVED PRODUCTS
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


# GET ALL APPROVED PRODUCTS
def get_all_approved_products():
    return Product.query.filter_by(
        status="approved"
    ).order_by(
        Product.created_at.desc()
    ).all()

    # GET USER BY ID
def get_user(user_id):
    return User.query.get(user_id)
    
    # ADD PRODUCT TO DATABASE
def add_product_to_db(product):
    try:
        db.session.add(product)
        db.session.commit()
        return product
    except Exception:
        db.session.rollback()
        raise