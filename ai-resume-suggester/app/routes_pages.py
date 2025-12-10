from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
)
import requests

pages_bp = Blueprint("pages", __name__)
API_BASE = "http://localhost:5000"  # same server in dev, adjust if needed


def get_token():
    return session.get("access_token")


@pages_bp.context_processor
def inject_token():
    # makes access_token available in all templates (used in base.html)
    return {"access_token": get_token()}


@pages_bp.route("/")
def index():
    return render_template("index.html")


@pages_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        resp = requests.post(
            f"{API_BASE}/api/auth/login",
            json={"email": email, "password": password},
            timeout=5,
        )
        data = resp.json()

        if resp.status_code == 200 and "access_token" in data:
            session["access_token"] = data["access_token"]
            flash("Logged in successfully.")
            return redirect(url_for
("pages.index"))