
def test_register_user_successfully(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "Password123"
        }
    )

    assert response.status_code == 201
    assert response.json["message"] == "Account created successfully."
    assert response.json["user"]["email"] == "newuser@example.com"


def test_register_duplicate_email(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "firstuser",
            "email": "duplicate@example.com",
            "password": "Password123"
        }
    )

    response = client.post(
        "/api/auth/register",
        json={
            "username": "seconduser",
            "email": "duplicate@example.com",
            "password": "Password123"
        }
    )

    assert response.status_code == 409


def test_register_rejects_short_password(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "123"
        }
    )

    assert response.status_code == 400


def test_login_successfully(client, test_user):
    response = client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200
    assert response.json["message"] == "Login successful."


def test_login_rejects_wrong_password(client, test_user):
    response = client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status_code == 401


def test_current_user_requires_login(client):
    response = client.get("/api/auth/me")

    assert response.status_code == 401


def test_current_user_after_login(client, test_user):
    client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.get("/api/auth/me")

    assert response.status_code == 200
    assert response.json["user"]["email"] == "test@example.com"


def test_logout_successfully(client, test_user):
    client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post("/api/auth/logout")

    assert response.status_code == 200

    current_user_response = client.get("/api/auth/me")

    assert current_user_response.status_code == 401
