from flask import Flask
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from pymongo import MongoClient
from dotenv import load_dotenv
import os

jwt = JWTManager()
bcrypt = Bcrypt()
mongo = None

def create_app():
    load_dotenv()

    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret")
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "jwt-secret")

    global mongo
    mongo = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017"))["ai_resume_db"]

    jwt.init_app(app)
    bcrypt.init_app(app)

    from .routes_auth import auth_bp
    from .routes_resume import resume_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(resume_bp, url_prefix="/api/resumes")

    @app.route("/")
    def home():
        return "AI Resume Suggester API is running"

    return app
