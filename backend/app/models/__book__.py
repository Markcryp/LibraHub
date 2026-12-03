from app.extensions import db


class Book(db.Model):
    __tablename__ = "books"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    author = db.Column(
        db.String(150),
        nullable=False
    )

    category = db.Column(
        db.String(100),
        nullable=False
    )

    isbn = db.Column(
        db.String(20),
        unique=True,
        nullable=False
    )

    total_copies = db.Column(
        db.Integer,
        nullable=False,
        default=1
    )

    available_copies = db.Column(
        db.Integer,
        nullable=False,
        default=1
    )

    borrowings = db.relationship(
        "Borrowing",
        back_populates="book"
    )

    def __repr__(self):
        return f"<Book {self.title}>"