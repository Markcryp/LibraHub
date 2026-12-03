
from app.extensions import db
from app.models import Borrowing


def login_as_user(client):
    return client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "TestPassword123"
        }
    )


def login_as_admin(client):
    return client.post(
        "/api/auth/login",
        json={
            "email": "admin@example.com",
            "password": "AdminPassword123"
        }
    )


def create_borrowing(user, book):
    borrowing = Borrowing(
        user_id=user.id,
        book_id=book.id,
        status="borrowed"
    )

    book.available_copies -= 1

    db.session.add(borrowing)
    db.session.commit()

    return borrowing


def test_user_can_borrow_book(client, test_user, test_book):
    login_as_user(client)

    response = client.post(
        "/api/borrowings",
        json={"book_id": test_book.id}
    )

    assert response.status_code == 201
    assert response.json["message"] == "Book borrowed successfully."

    borrowing = Borrowing.query.first()

    assert borrowing is not None
    assert borrowing.user_id == test_user.id
    assert borrowing.book_id == test_book.id
    assert borrowing.due_date is not None


def test_unauthenticated_user_cannot_borrow_book(client, test_book):
    response = client.post(
        "/api/borrowings",
        json={"book_id": test_book.id}
    )

    assert response.status_code == 401


def test_user_cannot_borrow_unavailable_book(
    client,
    test_user,
    test_book
):
    test_book.available_copies = 0
    db.session.commit()

    login_as_user(client)

    response = client.post(
        "/api/borrowings",
        json={"book_id": test_book.id}
    )

    # HTTP 409 means the request conflicts with the book's current state.
    assert response.status_code == 409


def test_user_cannot_borrow_same_book_twice(
    client,
    test_user,
    test_book
):
    login_as_user(client)

    first_response = client.post(
        "/api/borrowings",
        json={"book_id": test_book.id}
    )

    second_response = client.post(
        "/api/borrowings",
        json={"book_id": test_book.id}
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_borrowing_reduces_available_copies(
    client,
    test_user,
    test_book
):
    original_copies = test_book.available_copies

    login_as_user(client)

    response = client.post(
        "/api/borrowings",
        json={"book_id": test_book.id}
    )

    assert response.status_code == 201

    db.session.refresh(test_book)

    assert test_book.available_copies == original_copies - 1


def test_user_can_view_own_borrowings(
    client,
    test_user,
    test_book
):
    create_borrowing(test_user, test_book)

    login_as_user(client)

    response = client.get("/api/borrowings/my")

    assert response.status_code == 200
    assert len(response.json["borrowings"]) == 1


def test_user_can_return_own_book(
    client,
    test_user,
    test_book
):
    borrowing = create_borrowing(test_user, test_book)

    login_as_user(client)

    response = client.post(
        f"/api/borrowings/{borrowing.id}/return"
    )

    assert response.status_code == 200

    db.session.refresh(borrowing)
    db.session.refresh(test_book)

    assert borrowing.status == "returned"
    assert borrowing.return_date is not None
    assert test_book.available_copies == 5


def test_user_cannot_return_another_users_book(
    client,
    app,
    test_user,
    test_book
):
    from app.models import User

    another_user = User(
        username="anotheruser",
        email="another@example.com",
        role="user"
    )

    another_user.set_password("AnotherPassword123")

    db.session.add(another_user)
    db.session.commit()

    borrowing = create_borrowing(another_user, test_book)

    login_as_user(client)

    response = client.post(
        f"/api/borrowings/{borrowing.id}/return"
    )

    assert response.status_code == 404


def test_user_cannot_return_book_twice(
    client,
    test_user,
    test_book
):
    borrowing = create_borrowing(test_user, test_book)

    login_as_user(client)

    first_response = client.post(
        f"/api/borrowings/{borrowing.id}/return"
    )

    second_response = client.post(
        f"/api/borrowings/{borrowing.id}/return"
    )

    assert first_response.status_code == 200

    # HTTP 409 means the book has already been returned.
    assert second_response.status_code == 409


def test_admin_can_view_all_borrowings(
    client,
    admin_user,
    test_user,
    test_book
):
    create_borrowing(test_user, test_book)

    login_as_admin(client)

    response = client.get("/api/borrowings")

    assert response.status_code == 200
    assert len(response.json["borrowings"]) == 1
