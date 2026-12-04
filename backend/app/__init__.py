
import os
from pathlib import Path
from datetime import timedelta

from flask import Flask, jsonify, request, session, send_from_directory
from flask_cors import CORS
from flask_wtf.csrf import CSRFError

from config import Config
from app.extensions import db, migrate, csrf


def create_app():
    project_root = Path(__file__).resolve().parents[2]
    frontend_dist = project_root / "frontend" / "dist"

    app = Flask(__name__, static_folder=None)

    app.config.from_object(Config)

    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SECURE=True,
        SESSION_COOKIE_SAMESITE="Lax",
        PERMANENT_SESSION_LIFETIME=timedelta(days=7),
        WTF_CSRF_HEADERS=["X-CSRFToken"],
        WTF_CSRF_SSL_STRICT=False,
    )

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    # CORS configuration
    frontend_url = os.getenv(
        "FRONTEND_URL",
        "http://localhost:5173"
    ).rstrip("/")

    CORS(
        app,
        supports_credentials=True,
        allow_headers=["Content-Type", "X-CSRFToken"],
        resources={
            r"/api/*": {
                "origins": [frontend_url]
            }
        }
    )

    # Register models
    from app.models import User, Book, Borrowing

    # Register routes
    from app.routes.health import health_bp
    from app.routes.auth import auth_bp
    from app.routes.books import books_bp
    from app.routes.borrowings import borrowings_bp

    app.register_blueprint(health_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(books_bp)
    app.register_blueprint(borrowings_bp)

    # Log CSRF failures without exposing cookie values
    @app.errorhandler(CSRFError)
    def handle_csrf_error(error):
        app.logger.warning(
            "CSRF validation failed: %s | Cookies received: %s | Session keys: %s",
            error.description,
            list(request.cookies.keys()),
            list(session.keys())
        )

        return jsonify({
            "error": "CSRF validation failed",
            "details": error.description
        }), 400

    # Serve the React application
    @app.route("/", defaults={"path": ""})
    @app.route("/<path:path>")
    def serve_frontend(path):
        if path.startswith("api/"):
            return jsonify({"error": "API endpoint not found"}), 404

        if not frontend_dist.exists():
            return jsonify({
                "error": "Frontend build not found"
            }), 503

        requested_file = frontend_dist / path

        if path and requested_file.is_file():
            return send_from_directory(frontend_dist, path)

        return send_from_directory(frontend_dist, "index.html")

    return app
