
from datetime import timedelta

from flask import Flask
from flask_cors import CORS

from config import Config
from app.extensions import db, migrate, csrf


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    # Session and cookie security
    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=False,  # Local HTTP development only
        PERMANENT_SESSION_LIFETIME=timedelta(days=7),
        WTF_CSRF_HEADERS=["X-CSRFToken"],
    )

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    # React frontend access
    CORS(
        app,
        supports_credentials=True,
        allow_headers=["Content-Type", "X-CSRFToken"],
        resources={
            r"/api/*": {
                "origins": ["http://localhost:5173"]
            }
        }
    )

    # Import models
    from app.models import User, Book, Borrowing

    # Import routes
    from app.routes.health import health_bp
    from app.routes.auth import auth_bp
    from app.routes.books import books_bp
    from app.routes.borrowings import borrowings_bp

    # Register routes
    app.register_blueprint(health_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(books_bp)
    app.register_blueprint(borrowings_bp)

    return app
