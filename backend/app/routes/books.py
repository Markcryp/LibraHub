
from sqlalchemy import or_, select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from flask import Blueprint, request, jsonify, current_app

from app.extensions import db
from app.models import Book, Borrowing
from app.routes.decorators import admin_required


books_bp = Blueprint("books", __name__, url_prefix="/api/books")


def book_to_dict(book):
    return {
        "id": book.id,
        "title": book.title,
        "author": book.author,
        "category": book.category,
        "isbn": book.isbn,
        "total_copies": book.total_copies,
        "available_copies": book.available_copies
    }


def validate_book_data(data, creating=False):
    if not isinstance(data, dict):
        return None, "A valid JSON request body is required."

    allowed_fields = {
        "title",
        "author",
        "category",
        "isbn",
        "total_copies"
    }

    if not creating and not data:
        return None, "Provide at least one field to update."

    if not set(data).issubset(allowed_fields):
        return None, "One or more fields are not allowed."

    result = {}

    field_limits = {
        "title": 200,
        "author": 150,
        "category": 100,
        "isbn": 20
    }

    for field, maximum in field_limits.items():
        if field in data or creating:
            value = data.get(field)

            if not isinstance(value, str) or not value.strip():
                return None, f"{field} must be a non-empty string."

            value = value.strip()

            if len(value) > maximum:
                return None, (
                    f"{field} cannot exceed {maximum} characters."
                )

            result[field] = value

    if "total_copies" in data or creating:
        copies = data.get("total_copies", 1)

        if type(copies) is not int or not 1 <= copies <= 10000:
            return None, (
                "total_copies must be an integer between 1 and 10000."
            )

        result["total_copies"] = copies

    return result, None


# CREATE: Add a new book
@books_bp.route("", methods=["POST"])
@admin_required
def add_book():
    data = request.get_json(silent=True)

    book_data, error = validate_book_data(
        data,
        creating=True
    )

    if error:
        return jsonify({"error": error}), 400

    existing_book = Book.query.filter_by(
        isbn=book_data["isbn"]
    ).first()

    if existing_book:
        return jsonify({
            "error": "A book with this ISBN already exists."
        }), 409

    book = Book(
        title=book_data["title"],
        author=book_data["author"],
        category=book_data["category"],
        isbn=book_data["isbn"],
        total_copies=book_data["total_copies"],
        available_copies=book_data["total_copies"]
    )

    try:
        db.session.add(book)
        db.session.commit()

        return jsonify({
            "message": "Book added successfully.",
            "book": book_to_dict(book)
        }), 201

    except IntegrityError:
        db.session.rollback()

        return jsonify({
            "error": "A book with this ISBN already exists."
        }), 409

    except SQLAlchemyError:
        db.session.rollback()

        current_app.logger.exception(
            "Database error while adding a book."
        )

        return jsonify({
            "error": "A database error occurred while adding the book."
        }), 500


# READ: Retrieve all books and support searching
@books_bp.route("", methods=["GET"])
def get_books():
    query = Book.query

    search = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()

    if len(search) > 100 or len(category) > 100:
        return jsonify({
            "error": "Search parameters cannot exceed 100 characters."
        }), 400

    if search:
        pattern = f"%{search}%"

        query = query.filter(
            or_(
                Book.title.ilike(pattern),
                Book.author.ilike(pattern),
                Book.isbn.ilike(pattern)
            )
        )

    if category:
        query = query.filter(
            Book.category.ilike(category)
        )

    books = query.order_by(Book.title.asc()).all()

    return jsonify({
        "count": len(books),
        "books": [book_to_dict(book) for book in books]
    }), 200


# READ: Retrieve one book
@books_bp.route("/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = db.session.get(Book, book_id)

    if book is None:
        return jsonify({
            "error": "Book not found."
        }), 404

    return jsonify({
        "book": book_to_dict(book)
    }), 200


# UPDATE: Edit a book
@books_bp.route("/<int:book_id>", methods=["PUT"])
@admin_required
def update_book(book_id):
    data = request.get_json(silent=True)

    book_data, error = validate_book_data(data)

    if error:
        return jsonify({"error": error}), 400

    try:
        # Lock the book row so inventory changes are coordinated
        # with borrowing and returning operations.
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

        if "isbn" in book_data:
            existing_book = Book.query.filter(
                Book.isbn == book_data["isbn"],
                Book.id != book.id
            ).first()

            if existing_book:
                db.session.rollback()

                return jsonify({
                    "error": "Another book already uses this ISBN."
                }), 409

        borrowed_count = Borrowing.query.filter_by(
            book_id=book.id,
            status="borrowed"
        ).count()

        new_total = book_data.get(
            "total_copies",
            book.total_copies
        )

        if new_total < borrowed_count:
            db.session.rollback()

            return jsonify({
                "error": (
                    "Total copies cannot be less than "
                    "the number currently borrowed."
                )
            }), 400

        for field in ("title", "author", "category", "isbn"):
            if field in book_data:
                setattr(book, field, book_data[field])

        book.total_copies = new_total

        # Recalculate inventory from the active borrowing records.
        book.available_copies = new_total - borrowed_count

        db.session.commit()

        return jsonify({
            "message": "Book updated successfully.",
            "book": book_to_dict(book)
        }), 200

    except IntegrityError:
        db.session.rollback()

        return jsonify({
            "error": "Could not update the book. Check that its ISBN is unique."
        }), 409

    except SQLAlchemyError:
        db.session.rollback()

        current_app.logger.exception(
            "Database error while updating a book."
        )

        return jsonify({
            "error": "A database error occurred while updating the book."
        }), 500


# DELETE: Remove a book
@books_bp.route("/<int:book_id>", methods=["DELETE"])
@admin_required
def delete_book(book_id):
    try:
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

        borrowing_history = Borrowing.query.filter_by(
            book_id=book.id
        ).first()

        if borrowing_history:
            db.session.rollback()

            return jsonify({
                "error": (
                    "This book has borrowing history "
                    "and cannot be deleted."
                )
            }), 409

        db.session.delete(book)
        db.session.commit()

        return jsonify({
            "message": "Book deleted successfully."
        }), 200

    except SQLAlchemyError:
        db.session.rollback()

        current_app.logger.exception(
            "Database error while deleting a book."
        )

        return jsonify({
            "error": "A database error occurred while deleting the book."
        }), 500
