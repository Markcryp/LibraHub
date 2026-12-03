
import pytest


@pytest.fixture
def csrf_client(client):
    """
    Enable CSRF protection specifically for security tests.
    The regular test suite continues using its existing configuration.
    """
    client.application.config["WTF_CSRF_ENABLED"] = True
    return client


def get_csrf_token(client):
    """Request a CSRF token from the Flask API."""
    response = client.get("/api/auth/csrf")

    assert response.status_code == 200
    assert "csrf_token" in response.json

    return response.json["csrf_token"]


def test_csrf_token_endpoint_returns_token(csrf_client):
    response = csrf_client.get("/api/auth/csrf")

    assert response.status_code == 200
    assert response.json["csrf_token"]


def test_registration_rejects_request_without_csrf_token(csrf_client):
    response = csrf_client.post(
        "/api/auth/register",
        json={
            "username": "securityuser",
            "email": "security@example.com",
            "password": "Password123"
        }
    )

    assert response.status_code == 400


def test_registration_accepts_valid_csrf_token(csrf_client):
    token = get_csrf_token(csrf_client)

    response = csrf_client.post(
        "/api/auth/register",
        json={
            "username": "securityuser",
            "email": "security@example.com",
            "password": "Password123"
        },
        headers={
            "X-CSRFToken": token
        }
    )

    assert response.status_code == 201


def test_logout_rejects_invalid_csrf_token(csrf_client):
    response = csrf_client.post(
        "/api/auth/logout",
        headers={
            "X-CSRFToken": "invalid-token"
        }
    )

    assert response.status_code == 400


def test_logout_rejects_request_without_csrf_token(csrf_client):
    response = csrf_client.post("/api/auth/logout")

    assert response.status_code == 400


def test_get_requests_do_not_require_csrf_token(csrf_client):
    response = csrf_client.get("/api/books")

    assert response.status_code == 200
