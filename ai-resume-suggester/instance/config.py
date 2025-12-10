import os
from dotenv import load_dotenv

# Load .env file in project root
load_dotenv()

class Config:
    # Flask secret key (used for sessions, flash messages, etc.)
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")

    # JWT secret key for flask-jwt-extended
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt-secret")

    # Mongo connection string and DB name
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "ai_resume_db")
