
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from config import Config
from models import db

# Authentication imports
from apps.auth.auth_common import auth_bp, bcrypt
from apps.auth.login.login_routes import login_bp
# Import registration module
from apps.auth.registration import registration_routes

# Import login module
from apps.auth.login import login_routes

# Product API import
from apps.products import product_bp
from apps.categories.category_routes import category_bp

# seller 
from apps.cart.cart_routes import cart_bp
from apps.seller.seller_routes import seller_bp
#profile

# Orders
from apps.orders.order_routes import order_bp
from apps.orders.order_model import create_order_tables

# Payments
from apps.payments.payment_routes import payment_bp
from apps.payments.payment_model import Payment


#review
from apps.reviews.review_routes import review_bp
app = Flask(__name__)

# Load configuration
app.config.from_object(Config)

# Initialize extensions
CORS(app)
db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)


# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(login_bp)
app.register_blueprint(product_bp)
app.register_blueprint(category_bp, url_prefix="/api/categories")
app.register_blueprint(profile_bp)
app.register_blueprint(review_bp)
app.register_blueprint(cart_bp)
app.register_blueprint(order_bp, url_prefix="/api/orders")
app.register_blueprint(payment_bp)

# Seller Management API
app.register_blueprint(
    seller_bp,
    url_prefix="/api/seller"
)

@app.route("/")
def home():
    return {
        "success": True,
        "message": "IndiaEatZ Backend is Running Successfully!"
    }


# Create database tables
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)
