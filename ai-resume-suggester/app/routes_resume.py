from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from .models import resumes_collection
from .services import generate_resume_suggestions

resume_bp = Blueprint("resume", __name__)

@resume_bp.post("/")
@jwt_required()
def create_resume():
    data = request.get_json()
    target_role = data.get("target_role")
    skills = data.get("skills", [])

    if not target_role:
        return jsonify({"msg": "target_role is required"}), 400

    suggestions = generate_resume_suggestions(target_role, skills)

    doc = {
        "user_id": get_jwt_identity(),
        "target_role": target_role,
        "skills": skills,
        "suggestions": suggestions,
    }

    resumes = resumes_collection()
    result = resumes.insert_one(doc)
    return jsonify({"id": str(result.inserted_id), "suggestions": suggestions}), 201

@resume_bp.get("/")
@jwt_required()
def list_resumes():
    resumes = resumes_collection()
    user_id = get_jwt_identity()
    items = []
    for r in resumes.find({"user_id": user_id}):
        r["_id"] = str(r["_id"])
        items.append(r)
    return jsonify(items), 200
