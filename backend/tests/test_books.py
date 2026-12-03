
def login_as_admin(client):
    return client.post(
        "/api/auth/login",
        json={
            "email": "admin@example.com",
            "password": "AdminPassword123"
        }
    )


def login_as_user(client):
    return client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "TestPassword123"
        }
    )


def test_admin_can_add_book(client, admin_user):
    login_as_admin(client)

    response = client.post(
        "/api/books",
        json={
            "title": "Python Crash Course",
            "author": "Eric Matthes",
            "category": "Programming",
            "isbn": "9781593279288",
            "total_copies": 5
        }
    )

    assert response.status_code == 201
    assert response.json["book"]["title"] == "Python Crash Course"


def test_user_cannot_add_book(client, test_user):
    login_as_user(client)

    response = client.post(
        "/api/books",
        json={
            "title": "Python Crash Course",
            "author": "Eric Matthes",
            "category": "Programming",
            "isbn": "9781593279288",
            "total_copies": 5
        }
    )

    assert response.status_code == 403


def test_unauthenticated_user_cannot_add_book(client):
    response = client.post(
        "/api/books",
        json={
            "title": "Python Crash Course",
            "author": "Eric Matthes",
            "category": "Programming",
            "isbn": "9781593279288",
            "total_copies": 5
        }
    )

    assert response.status_code == 401


def test_duplicate_isbn_is_rejected(client, admin_user):
    login_as_admin(client)

    book_data = {
        "title": "Python Crash Course",
        "author": "Eric Matthes",
        "category": "Programming",
        "isbn": "9781593279288",
        "total_copies": 5
    }

    first_response = client.post(
        "/api/books",
        json=book_data
    )

    second_response = client.post(
        "/api/books",
        json=book_data
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_users_can_view_books(client, test_book):
    response = client.get("/api/books")

    assert response.status_code == 200
    assert len(response.json["books"]) == 1
    assert response.json["books"][0]["title"] == "The Pragmatic Programmer"


def test_users_can_search_books(client, test_book):
    response = client.get("/api/books?q=Pragmatic")

    assert response.status_code == 200
    assert len(response.json["books"]) == 1
    assert response.json["books"][0]["title"] == "The Pragmatic Programmer"


def test_admin_can_update_book(client, admin_user, test_book):
    login_as_admin(client)

    response = client.put(
        f"/api/books/{test_book.id}",
        json={
            "title": "The Pragmatic Programmer Updated",
            "author": "David Thomas and Andrew Hunt",
            "category": "Software Engineering",
            "isbn": "9780135957059",
            "total_copies": 8
        }
    )

    assert response.status_code == 200
    assert response.json["book"]["title"] == "The Pragmatic Programmer Updated"
    assert response.json["book"]["total_copies"] == 8


def test_admin_can_delete_book(client, admin_user, test_book):
    login_as_admin(client)

    response = client.delete(
        f"/api/books/{test_book.id}"
    )

    assert response.status_code == 200


def test_book_with_borrowing_history_cannot_be_deleted(
    client,
    admin_user,
    test_user,
    test_book,
    app
):
    from app.extensions import db
    from app.models import Borrowing

    borrowing = Borrowing(
        user_id=test_user.id,
        book_id=test_book.id,
        status="returned"
    )

    db.session.add(borrowing)
    db.session.commit()

    login_as_admin(client)

    response = client.delete(
        f"/api/books/{test_book.id}"
    )

    assert response.status_code == 409
