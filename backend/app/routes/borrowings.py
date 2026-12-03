
from datetime import datetime, timezone, timedelta

from flask import Blueprint, request, jsonify, g, current_app
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db
from app.models import Book, Borrowing
from app.routes.decorators import login_required, admin_required


borrowings_bp = Blueprint(
    "borrowings",
    __name__,
    url_prefix="/api/borrowings"
)


def get_borrowing_status(borrowing):
    if borrowing.status == "returned":
        return "returned"

    if borrowing.due_date:
        due_date = borrowing.due_date

        if due_date.tzinfo is None:
            due_date = due_date.replace(tzinfo=timezone.utc)

        if due_date < datetime.now(timezone.utc):
            return "overdue"

    return "borrowed"


def borrowing_to_dict(borrowing):
    book = borrowing.book

    return {
        "id": borrowing.id,
        "user_id": borrowing.user_id,
        "username": (
            borrowing.user.username
            if borrowing.user else "Unknown User"
        ),
        "book_id": borrowing.book_id,

        "book": {
            "id": book.id if book else None,
            "title": book.title if book else "Unknown Book",
            "author": book.author if book else "Unknown Author"
        },

        "book_title": book.title if book else "Unknown Book",
        "book_author": book.author if book else "Unknown Author",

        "borrow_date": (
            borrowing.borrow_date.isoformat()
            if borrowing.borrow_date else None
        ),

        "due_date": (
            borrowing.due_date.isoformat()
            if borrowing.due_date else None
        ),

        "return_date": (
            borrowing.return_date.isoformat()
            if borrowing.return_date else None
        ),

        "status": get_borrowing_status(borrowing)
    }


# BORROW A BOOK
@borrowings_bp.route("", methods=["POST"])
@login_required
def borrow_book():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "A JSON request body is required."
        }), 400

    book_id = data.get("book_id")

    if type(book_id) is not int or book_id <= 0:
        return jsonify({
            "error": "A valid book_id is required."
        }), 400

    try:
        # Lock the book row to prevent simultaneous borrowing
        # from reducing the available copies below zero.
        book = db.session.execute(
            select(Book)
            .where(Book.id == book_id)
            .with_for_update()
        ).scalar_one_or_none()

        if book is None:
            db.session.rollback()

            return jsonify({
                "error": "Book not found."
            }), 404

        if book.available_copies <= 0:
            db.session.rollback()

            return jsonify({
                "error": "This book is currently unavailable."
            }), 409

        # Prevent the same user from borrowing the same book twice
        # while an existing borrowing is still active.
        existing_borrowing = db.session.execute(
            select(Borrowing)
            .where(
                Borrowing.user_id == g.current_user.id,
                Borrowing.book_id == book.id,
                Borrowing.status == "borrowed"
            )
            .with_for_update()
        ).scalar_one_or_none()

        if existing_borrowing:
            db.session.rollback()

            return jsonify({
                "error": "You have already borrowed this book."
            }), 409

        now = datetime.now(timezone.utc)
        due_date = now + timedelta(days=14)

        borrowing = Borrowing(
            user_id=g.current_user.id,
            book_id=book.id,
            borrow_date=now,
            due_date=due_date,
            status="borrowed"
        )

        book.available_copies -= 1

        db.session.add(borrowing)
        db.session.commit()

        return jsonify({
            "message": "Book borrowed successfully.",
            "borrowing": borrowing_to_dict(borrowing),
            "available_copies": book.available_copies
        }), 201

    except SQLAlchemyError:
        db.session.rollback()

        current_app.logger.exception(
            "Database error while borrowing book."
        )

        return jsonify({
            "error": "A database error occurred while borrowing the book."
        }), 500


# VIEW MY BORROWINGS
@borrowings_bp.route("/my", methods=["GET"])
@login_required
def my_borrowings():
    borrowings = Borrowing.query.filter_by(
        user_id=g.current_user.id
    ).order_by(
        Borrowing.borrow_date.desc()
    ).all()

    return jsonify({
        "borrowings": [
            borrowing_to_dict(item) for item in borrowings
        ]
    }), 200


# VIEW ALL BORROWINGS - ADMIN ONLY
@borrowings_bp.route("", methods=["GET"])
@admin_required
def all_borrowings():
    borrowings = Borrowing.query.order_by(
        Borrowing.borrow_date.desc()
    ).all()

    return jsonify({
        "borrowings": [
            borrowing_to_dict(item) for item in borrowings
        ]
    }), 200


# RETURN A BOOK
@borrowings_bp.route("/<int:borrowing_id>/return", methods=["POST"])
@login_required
def return_book(borrowing_id):
    try:
        borrowing_query = select(Borrowing).where(
            Borrowing.id == borrowing_id
        )

        # Ordinary users can only find and return their own records.
        # Admins can access records belonging to any user.
        if g.current_user.role != "admin":
            borrowing_query = borrowing_query.where(
                Borrowing.user_id == g.current_user.id
            )

        borrowing = db.session.execute(
            borrowing_query.with_for_update()
        ).scalar_one_or_none()

        if borrowing is None:
            db.session.rollback()

            return jsonify({
                "error": "Borrowing record not found."
            }), 404

        if borrowing.status == "returned":
            db.session.rollback()

            return jsonify({
                "error": "This book has already been returned."
            }), 409

        book = db.session.execute(
            select(Book)
            .where(Book.id == borrowing.book_id)
            .with_for_update()
        ).scalar_one_or_none()

        if book is None:
            db.session.rollback()

            return jsonify({
                "error": "The associated book was not found."
            }), 404

        borrowing.status = "returned"
        borrowing.return_date = datetime.now(timezone.utc)

        book.available_copies = min(
            book.available_copies + 1,
            book.total_copies
        )

        db.session.commit()

        return jsonify({
            "message": "Book returned successfully.",
            "borrowing": borrowing_to_dict(borrowing),
            "available_copies": book.available_copies
        }), 200

    except SQLAlchemyError:
        db.session.rollback()

        current_app.logger.exception(
            "Database error while returning book."
        )

        return jsonify({
            "error": "A database error occurred while returning the book."
        }), 500
