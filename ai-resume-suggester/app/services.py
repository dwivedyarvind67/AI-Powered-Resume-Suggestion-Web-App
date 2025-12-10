def generate_resume_suggestions(role, skills):
    role = (role or "").lower()
    skills = skills or []

    suggestions = []

    if "full" in role and "stack" in role:
        suggestions.append("Built and maintained end-to-end web applications using modern JavaScript frameworks and REST APIs.")
        suggestions.append("Implemented authentication, authorization, and validation for user-facing features.")

    if "python" in skills:
        suggestions.append("Developed backend services and automation scripts using Python and Flask.")

    if "mongodb" in skills:
        suggestions.append("Designed and optimized NoSQL data models in MongoDB for high-read applications.")

    return suggestions
