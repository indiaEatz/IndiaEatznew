import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if not Config.SQLALCHEMY_DATABASE_URI:
    raise ValueError("DATABASE_URL is missing from .env")

if not Config.JWT_SECRET_KEY:
    raise ValueError("JWT_SECRET_KEY is missing from .env")