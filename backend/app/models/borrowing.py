
from datetime import datetime, timezone

from app.extensions import db


class Borrowing(db.Model):
    __tablename__ = "borrowings"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    book_id = db.Column(
        db.Integer,
        db.ForeignKey("books.id"),
        nullable=False
    )

    borrow_date = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    due_date = db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )

    return_date = db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="borrowed"
    )

    user = db.relationship(
        "User",
        back_populates="borrowings"
    )

    book = db.relationship(
        "Book",
        back_populates="borrowings"
    )

    def __repr__(self):
        return f"<Borrowing {self.id}: {self.status}>"
