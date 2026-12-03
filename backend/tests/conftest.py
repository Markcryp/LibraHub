
import pytest

from app import create_app
from app.extensions import db
from app.models import User, Book, Borrowing


class TestConfig:
    TESTING = True
    SECRET_KEY = "test-secret-key-for-librahub"
    SQLALCHEMY_DATABASE_URI = "sqlite://"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    WTF_CSRF_ENABLED = False

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"


@pytest.fixture
def app():
    application = create_app()

    application.config.from_object(TestConfig)

    with application.app_context():
        db.create_all()

        yield application

        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def test_user(app):
    user = User(
        username="testuser",
        email="test@example.com",
        role="user"
    )

    user.set_password("TestPassword123")

    db.session.add(user)
    db.session.commit()

    return user


@pytest.fixture
def admin_user(app):
    user = User(
        username="admin",
        email="admin@example.com",
        role="admin"
    )

    user.set_password("AdminPassword123")

    db.session.add(user)
    db.session.commit()

    return user


@pytest.fixture
def test_book(app):
    book = Book(
        title="The Pragmatic Programmer",
        author="David Thomas and Andrew Hunt",
        category="Software Development",
        isbn="9780135957059",
        total_copies=5,
        available_copies=5
    )

    db.session.add(book)
    db.session.commit()

    return book
