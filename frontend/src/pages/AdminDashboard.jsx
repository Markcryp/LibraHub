
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";
import "./AdminDashboard.css";

const emptyForm = {
    title: "",
    author: "",
    category: "",
    isbn: "",
    total_copies: 1
};

function AdminDashboard() {
    const navigate = useNavigate();

    const [books, setBooks] = useState([]);
    const [formData, setFormData] = useState(emptyForm);
    const [editingId, setEditingId] = useState(null);
    const [search, setSearch] = useState("");

    const [loading, setLoading] = useState(true);
    const [saving, setSaving] = useState(false);

    const [error, setError] = useState("");
    const [message, setMessage] = useState("");

    const loadBooks = async () => {
        setError("");

        try {
            const response = await api.get("/books");
            const data = response.data.books || response.data;

            setBooks(Array.isArray(data) ? data : []);
        } catch (err) {
            setError(
                err.response?.data?.error ||
                "Unable to load books."
            );
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        const checkAdmin = async () => {
            try {
                const response = await api.get("/auth/me");
                const currentUser =
                    response.data.user || response.data;

                if (currentUser.role !== "admin") {
                    navigate("/dashboard");
                    return;
                }

                await loadBooks();
            } catch {
                navigate("/login");
            }
        };

        checkAdmin();
    }, []);

    const handleChange = (event) => {
        const { name, value } = event.target;

        setFormData((previous) => ({
            ...previous,
            [name]: value
        }));
    };

    const resetForm = () => {
        setFormData(emptyForm);
        setEditingId(null);
    };

    const handleSubmit = async (event) => {
        event.preventDefault();

        setError("");
        setMessage("");
        setSaving(true);

        const payload = {
            ...formData,
            total_copies: Number(formData.total_copies)
        };

        try {
            if (editingId !== null) {
                await api.put(`/books/${editingId}`, payload);
                setMessage("Book updated successfully!");
            } else {
                await api.post("/books", payload);
                setMessage("Book added successfully!");
            }

            resetForm();
            await loadBooks();
        } catch (err) {
            setError(
                err.response?.data?.error ||
                err.response?.data?.message ||
                "Unable to save book."
            );
        } finally {
            setSaving(false);
        }
    };

    const handleEdit = (book) => {
        setEditingId(book.id);

        setFormData({
            title: book.title || "",
            author: book.author || "",
            category: book.category || "",
            isbn: book.isbn || "",
            total_copies: book.total_copies ?? 1
        });

        setMessage("");
        setError("");

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });
    };

    const handleDelete = async (bookId) => {
        const confirmed = window.confirm(
            "Are you sure you want to delete this book?"
        );

        if (!confirmed) return;

        setError("");
        setMessage("");

        try {
            await api.delete(`/books/${bookId}`);
            setMessage("Book deleted successfully!");
            await loadBooks();
        } catch (err) {
            setError(
                err.response?.data?.error ||
                err.response?.data?.message ||
                "Unable to delete book."
            );
        }
    };

    const handleLogout = async () => {
        try {
            await api.post("/auth/logout");
            navigate("/login");
        } catch {
            setError("Unable to log out.");
        }
    };

    const totalCopies = books.reduce(
        (total, book) => total + Number(book.total_copies || 0),
        0
    );

    const availableCopies = books.reduce(
        (total, book) => total + Number(book.available_copies || 0),
        0
    );

    const borrowedCopies = totalCopies - availableCopies;

    const filteredBooks = books.filter((book) => {
        const searchTerm = search.toLowerCase();

        return (
            book.title?.toLowerCase().includes(searchTerm) ||
            book.author?.toLowerCase().includes(searchTerm) ||
            book.category?.toLowerCase().includes(searchTerm) ||
            book.isbn?.toLowerCase().includes(searchTerm)
        );
    });

    if (loading) {
        return (
            <div className="admin-loading">
                <div className="admin-spinner"></div>
                <p>Loading LibraHub administration...</p>
            </div>
        );
    }

    return (
        <div className="admin-layout">

            {/* NAVIGATION */}
            <header className="admin-header">
                <div className="admin-brand">
                    <div className="admin-brand-icon">L</div>

                    <div>
                        <h2>LibraHub</h2>
                        <span>Library Management</span>
                    </div>
                </div>

                <nav className="admin-nav">
                    <button
                        className="admin-nav-button"
                        onClick={() => navigate("/dashboard")}
                    >
                        User Dashboard
                    </button>

                    <button
                        className="admin-logout-button"
                        onClick={handleLogout}
                    >
                        Logout
                    </button>
                </nav>
            </header>

            <main className="admin-main">

                {/* PAGE INTRO */}
                <section className="admin-intro">
                    <div>
                        <span className="admin-eyebrow">
                            ADMINISTRATION
                        </span>

                        <h1>Library Overview</h1>

                        <p>
                            Manage your catalogue, monitor inventory
                            and keep your library organised.
                        </p>
                    </div>

                    <button
                        className="admin-refresh-button"
                        onClick={loadBooks}
                    >
                        ↻ Refresh Data
                    </button>
                </section>

                {/* NOTIFICATIONS */}
                {error && (
                    <div className="admin-error">
                        {error}
                    </div>
                )}

                {message && (
                    <div className="admin-success">
                        {message}
                    </div>
                )}

                {/* STATISTICS */}
                <section className="admin-summary">

                    <div className="admin-stat">
                        <div className="admin-stat-top">
                            <span>Total Titles</span>
                            <span className="admin-stat-icon">📚</span>
                        </div>

                        <h2>{books.length}</h2>

                        <p>Books in your catalogue</p>
                    </div>

                    <div className="admin-stat">
                        <div className="admin-stat-top">
                            <span>Total Copies</span>
                            <span className="admin-stat-icon">📖</span>
                        </div>

                        <h2>{totalCopies}</h2>

                        <p>Physical book copies</p>
                    </div>

                    <div className="admin-stat">
                        <div className="admin-stat-top">
                            <span>Available Copies</span>
                            <span className="admin-stat-icon">✓</span>
                        </div>

                        <h2>{availableCopies}</h2>

                        <p>Currently available</p>
                    </div>

                    <div className="admin-stat">
                        <div className="admin-stat-top">
                            <span>Borrowed Copies</span>
                            <span className="admin-stat-icon">↗</span>
                        </div>

                        <h2>{borrowedCopies}</h2>

                        <p>Currently borrowed</p>
                    </div>

                </section>

                {/* ADD / EDIT BOOK FORM */}
                <section className="admin-form-section">

                    <div className="admin-section-heading">
                        <div>
                            <span className="admin-eyebrow">
                                CATALOGUE MANAGEMENT
                            </span>

                            <h2>
                                {editingId !== null
                                    ? "Edit Book Details"
                                    : "Add a New Book"}
                            </h2>

                            <p>
                                Enter the book information below.
                            </p>
                        </div>
                    </div>

                    <form onSubmit={handleSubmit}>

                        <div className="admin-form-grid">

                            <div className="admin-form-group">
                                <label htmlFor="title">
                                    Book Title
                                </label>

                                <input
                                    id="title"
                                    name="title"
                                    value={formData.title}
                                    onChange={handleChange}
                                    placeholder="Enter book title"
                                    required
                                />
                            </div>

                            <div className="admin-form-group">
                                <label htmlFor="author">
                                    Author
                                </label>

                                <input
                                    id="author"
                                    name="author"
                                    value={formData.author}
                                    onChange={handleChange}
                                    placeholder="Enter author name"
                                    required
                                />
                            </div>

                            <div className="admin-form-group">
                                <label htmlFor="category">
                                    Category
                                </label>

                                <input
                                    id="category"
                                    name="category"
                                    value={formData.category}
                                    onChange={handleChange}
                                    placeholder="e.g. Programming"
                                    required
                                />
                            </div>

                            <div className="admin-form-group">
                                <label htmlFor="isbn">
                                    ISBN
                                </label>

                                <input
                                    id="isbn"
                                    name="isbn"
                                    value={formData.isbn}
                                    onChange={handleChange}
                                    placeholder="Enter unique ISBN"
                                    required
                                />
                            </div>

                            <div className="admin-form-group">
                                <label htmlFor="total_copies">
                                    Total Copies
                                </label>

                                <input
                                    id="total_copies"
                                    type="number"
                                    name="total_copies"
                                    value={formData.total_copies}
                                    onChange={handleChange}
                                    min="1"
                                    required
                                />
                            </div>

                        </div>

                        <div className="admin-form-buttons">

                            <button
                                type="submit"
                                className="admin-submit-button"
                                disabled={saving}
                            >
                                {saving
                                    ? "Saving..."
                                    : editingId !== null
                                        ? "Update Book"
                                        : "+ Add Book"}
                            </button>

                            {editingId !== null && (
                                <button
                                    type="button"
                                    className="admin-cancel-button"
                                    onClick={resetForm}
                                >
                                    Cancel Editing
                                </button>
                            )}

                        </div>

                    </form>
                </section>

                {/* BOOK CATALOGUE */}
                <section className="admin-books-section">

                    <div className="admin-books-heading">
                        <div>
                            <span className="admin-eyebrow">
                                YOUR COLLECTION
                            </span>

                            <h2>Manage Books</h2>

                            <p>
                                View, search, edit and remove books
                                from your library.
                            </p>
                        </div>

                        <span className="admin-book-count">
                            {books.length} Titles
                        </span>
                    </div>

                    <div className="admin-search-wrapper">
                        <span>⌕</span>

                        <input
                            type="text"
                            placeholder="Search by title, author, category or ISBN..."
                            value={search}
                            onChange={(event) => setSearch(event.target.value)}
                        />
                    </div>

                    {filteredBooks.length === 0 ? (
                        <div className="admin-empty">
                            <div className="admin-empty-icon">📚</div>

                            <h3>
                                {books.length === 0
                                    ? "Your catalogue is empty"
                                    : "No matching books found"}
                            </h3>

                            <p>
                                {books.length === 0
                                    ? "Add your first book using the form above."
                                    : "Try searching with a different keyword."}
                            </p>
                        </div>
                    ) : (
                        <div className="admin-table-wrapper">

                            <table className="admin-table">

                                <thead>
                                    <tr>
                                        <th>Book Details</th>
                                        <th>Category</th>
                                        <th>ISBN</th>
                                        <th>Total</th>
                                        <th>Available</th>
                                        <th>Actions</th>
                                    </tr>
                                </thead>

                                <tbody>
                                    {filteredBooks.map((book) => (
                                        <tr key={book.id}>

                                            <td>
                                                <div className="admin-book-details">
                                                    <strong>{book.title}</strong>
                                                    <span>{book.author}</span>
                                                </div>
                                            </td>

                                            <td>
                                                <span className="admin-category">
                                                    {book.category}
                                                </span>
                                            </td>

                                            <td>{book.isbn}</td>

                                            <td>{book.total_copies}</td>

                                            <td>
                                                <span className="admin-available">
                                                    {book.available_copies}
                                                </span>
                                            </td>

                                            <td>
                                                <div className="table-actions">

                                                    <button
                                                        className="admin-edit-button"
                                                        onClick={() => handleEdit(book)}
                                                    >
                                                        Edit
                                                    </button>

                                                    <button
                                                        className="admin-delete-button"
                                                        onClick={() => handleDelete(book.id)}
                                                    >
                                                        Delete
                                                    </button>

                                                </div>
                                            </td>

                                        </tr>
                                    ))}
                                </tbody>

                            </table>

                        </div>
                    )}

                </section>

            </main>

            <footer className="admin-footer">
                <p>
                    © {new Date().getFullYear()} LibraHub.
                    Library Management System.
                </p>
            </footer>

        </div>
    );
}

export default AdminDashboard;
