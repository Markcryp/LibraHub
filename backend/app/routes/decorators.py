
from functools import wraps

from flask import session, jsonify, g

from app.extensions import db
from app.models import User


def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        user_id = session.get("user_id")

        if not user_id:
            return jsonify({
                "error": "Authentication required."
            }), 401

        user = db.session.get(User, user_id)

        if user is None:
            session.clear()

            return jsonify({
                "error": "User account not found."
            }), 401

        g.current_user = user

        return func(*args, **kwargs)

    return wrapper


def admin_required(func):
    @wraps(func)
    @login_required
    def wrapper(*args, **kwargs):
        if g.current_user.role != "admin":
            return jsonify({
                "error": "Administrator access required."
            }), 403

        return func(*args, **kwargs)

    return wrapper
