from flask import Blueprint, jsonify, current_app
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db

health_bp = Blueprint("health", __name__)


@health_bp.route("/api/health", methods=["GET"])
def health_check():

    try:
        # Test the database connection
        db.session.execute(text("SELECT 1"))

        return jsonify({
            "status": "success",
            "message": "Library API is running",
            "database": "connected"
        }), 200

    except SQLAlchemyError:
        current_app.logger.exception("Database health check failed")

        return jsonify({
            "status": "error",
            "message": "Database connection failed",
            "database": "disconnected"
        }), 503
