from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from . import bcrypt
from .models import users_collection

auth_bp = Blueprint("auth", __name__)

@auth_bp.post("/register")
def register():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"msg": "Email and password required"}), 400

    users = users_collection()
    if users.find_one({"email": email}):
        return jsonify({"msg": "User already exists"}), 400

    hashed = bcrypt.generate_password_hash(password).decode("utf-8")

    users.insert_one({"email": email, "password": hashed})
    return jsonify({"msg": "User registered"}), 201

@auth_bp.post("/login")
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    users = users_collection()
    user = users.find_one({"email": email})
    if not user or not bcrypt.check_password_hash(user["password"], password):
        return jsonify({"msg": "Invalid credentials"}), 401

    token = create_access_token(identity=str(user["_id"]))
    return jsonify({"access_token": token}), 200

@auth_bp.get("/me")
@jwt_required()
def me():
    user_id = get_jwt_identity()
    return jsonify({"user_id": user_id}), 200
