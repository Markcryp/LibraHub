
import os
from datetime import timedelta

from flask import Flask
from flask_cors import CORS

from config import Config
from app.extensions import db, migrate, csrf


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    frontend_url = os.getenv(
        "FRONTEND_URL",
        "http://localhost:5173"
    ).rstrip("/")

    secure_cookie = (
        os.getenv("SESSION_COOKIE_SECURE", "false").lower() == "true"
    )

    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SECURE=secure_cookie,
        SESSION_COOKIE_SAMESITE="None",
        PERMANENT_SESSION_LIFETIME=timedelta(days=7),
        WTF_CSRF_HEADERS=["X-CSRFToken"],
    )

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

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

    from app.models import User, Book, Borrowing

    from app.routes.health import health_bp
    from app.routes.auth import auth_bp
    from app.routes.books import books_bp
    from app.routes.borrowings import borrowings_bp

    app.register_blueprint(health_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(books_bp)
    app.register_blueprint(borrowings_bp)

    return app
