
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from config import Config
from models import db

# Authentication
from apps.auth.auth_common import auth_bp, bcrypt
from apps.auth.login import login_bp
from apps.auth.registration import registration_routes

# Products
from apps.products.product_routes import product_bp

# Sellers
from apps.seller.seller_routes import seller_bp

# Categories
from apps.categories.category_routes import category_bp

# Cart
from apps.cart.cart_routes import cart_bp

# Orders
from apps.orders.order_routes import order_bp
from apps.orders.order_model import create_order_tables

#swagger
from flasgger import Swagger


# Initialize Flask application
app = Flask(__name__)

# Load configuration
app.config.from_object(Config)

# Swagger Configuration
app.config["SWAGGER"] = {
    "title": "IndiaEatZ API Documentation",
    "uiversion": 3
}

swagger = Swagger(app)

# Initialize extensions
CORS(app)
db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)


# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(login_bp)

app.register_blueprint(product_bp)
app.register_blueprint(seller_bp, url_prefix="/api/sellers")
app.register_blueprint(category_bp, url_prefix="/api/categories")
app.register_blueprint(cart_bp)
app.register_blueprint(order_bp, url_prefix="/api/orders")


# Home route
@app.route("/")
def home():
    return {
        "success": True,
        "message": "IndiaEatZ Backend is Running Successfully!"
    }


# Initialize database tables
with app.app_context():
    db.create_all()
    create_order_tables()


# Run Flask server
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
