
import re

from flask import Blueprint, request, jsonify, session, g
from flask_wtf.csrf import generate_csrf
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import User
from app.routes.decorators import login_required


auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


def valid_email(email):
    """Perform basic email format validation."""
    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    return re.fullmatch(pattern, email) is not None


@auth_bp.route("/csrf", methods=["GET"])
def get_csrf_token():
    """Generate a CSRF token for the frontend."""
    return jsonify({
        "csrf_token": generate_csrf()
    }), 200


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "A valid JSON request body is required."
        }), 400

    username = data.get("username", "")
    email = data.get("email", "")
    password = data.get("password", "")

    if not isinstance(username, str) or not isinstance(email, str):
        return jsonify({
            "error": "Username and email must be text."
        }), 400

    if not isinstance(password, str):
        return jsonify({
            "error": "Password must be text."
        }), 400

    username = username.strip()
    email = email.strip().lower()

    if not username or not email or not password:
        return jsonify({
            "error": "All fields are required."
        }), 400

    if len(username) > 80:
        return jsonify({
            "error": "Username cannot exceed 80 characters."
        }), 400

    if len(email) > 120 or not valid_email(email):
        return jsonify({
            "error": "Please provide a valid email address."
        }), 400

    if len(password) < 8:
        return jsonify({
            "error": "Password must contain at least 8 characters."
        }), 400

    if len(password) > 128:
        return jsonify({
            "error": "Password cannot exceed 128 characters."
        }), 400

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return jsonify({
            "error": "An account with this email already exists."
        }), 409

    user = User(
        username=username,
        email=email,
        role="user"
    )

    user.set_password(password)

    try:
        db.session.add(user)
        db.session.commit()

    except IntegrityError:
        db.session.rollback()

        return jsonify({
            "error": "An account with this email already exists."
        }), 409

    return jsonify({
        "message": "Account created successfully.",
        "user": user.to_dict()
    }), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "A valid JSON request body is required."
        }), 400

    email = data.get("email", "")
    password = data.get("password", "")

    if not isinstance(email, str) or not isinstance(password, str):
        return jsonify({
            "error": "Email and password must be text."
        }), 400

    email = email.strip().lower()

    if not email or not password:
        return jsonify({
            "error": "Email and password are required."
        }), 400

    if len(email) > 120 or len(password) > 128:
        return jsonify({
            "error": "Invalid email or password."
        }), 401

    user = User.query.filter_by(email=email).first()

    if user is None or not user.check_password(password):
        return jsonify({
            "error": "Invalid email or password."
        }), 401

    # Start a fresh permanent session
    session.clear()
    session.permanent = True
    session["user_id"] = user.id

    return jsonify({
        "message": "Login successful.",
        "user": user.to_dict()
    }), 200


@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()

    return jsonify({
        "message": "Logout successful."
    }), 200


@auth_bp.route("/me", methods=["GET"])
@login_required
def current_user():
    return jsonify({
        "user": g.current_user.to_dict()
    }), 200
