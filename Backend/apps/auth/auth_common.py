from flask import Blueprint
from flask_bcrypt import Bcrypt

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/api/users"
)

bcrypt = Bcrypt()