import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import api from "../services/api";
import "./Dashboard.css";

function Dashboard() {
    const navigate = useNavigate();

    const [user, setUser] = useState(null);
    const [books, setBooks] = useState([]);
    const [borrowings, setBorrowings] = useState([]);
    const [search, setSearch] = useState("");
    const [loading, setLoading] = useState(true);
    const [borrowingId, setBorrowingId] = useState(null);
    const [error, setError] = useState("");
    const [success, setSuccess] = useState("");

    const loadDashboard = async () => {
        try {
            setLoading(true);
            setError("");

            const [userResponse, booksResponse, borrowingsResponse] =
                await Promise.all([
                    api.get("/auth/me"),
                    api.get("/books"),
                    api.get("/borrowings/my")
                ]);

            const currentUser =
                userResponse.data.user || userResponse.data;

            const bookData =
                booksResponse.data.books || booksResponse.data;

            const borrowingData =
                borrowingsResponse.data.borrowings ||
                borrowingsResponse.data;

            setUser(currentUser);
            setBooks(Array.isArray(bookData) ? bookData : []);
            setBorrowings(
                Array.isArray(borrowingData) ? borrowingData : []
            );
        } catch (err) {
            console.error("Dashboard loading error:", err);

            if (err.response?.status === 401) {
                navigate("/login", { replace: true });
                return;
            }

            setError(
                err.response?.data?.message ||
                "Unable to load dashboard information."
            );
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        loadDashboard();
    }, []);

    const handleBorrow = async (bookId) => {
        try {
            setBorrowingId(bookId);
            setError("");
            setSuccess("");

            await api.post("/borrowings", {
                book_id: bookId
            });

            setSuccess("Book borrowed successfully!");

            await loadDashboard();
        } catch (err) {
            setError(
                err.response?.data?.message ||
                "Unable to borrow this book."
            );
        } finally {
            setBorrowingId(null);
        }
    };

    const handleLogout = async () => {
        try {
            await api.post("/auth/logout");
            navigate("/login", { replace: true });
        } catch (err) {
            console.error("Logout error:", err);
            setError("Unable to log out. Please try again.");
        }
    };

    const filteredBooks = books.filter((book) => {
        const searchTerm = search.toLowerCase().trim();

        return (
            book.title?.toLowerCase().includes(searchTerm) ||
            book.author?.toLowerCase().includes(searchTerm) ||
            book.category?.toLowerCase().includes(searchTerm) ||
            book.isbn?.toLowerCase().includes(searchTerm)
        );
    });

    const availableCopies = books.reduce(
        (total, book) =>
            total + Number(book.available_copies || 0),
        0
    );

    const activeBorrowings = borrowings.filter(
        (borrowing) =>
            borrowing.status === "borrowed" ||
            borrowing.status === "overdue"
    ).length;

    if (loading && !user) {
        return (
            <div className="dashboard-loading">
                <div className="loading-spinner"></div>
                <p>Preparing your library dashboard...</p>
            </div>
        );
    }

    return (
        <div className="dashboard-container">
            <header className="dashboard-header">
                <Link to="/" className="dashboard-brand">
                    <span>📚</span>
                    Libra<span>Hub</span>
                </Link>

                <nav className="dashboard-nav">
                    <Link to="/dashboard" className="nav-active">
                        Dashboard
                    </Link>

                    <Link to="/borrowings">
                        My Borrowings
                    </Link>

                    {user?.role === "admin" && (
                        <Link to="/admin">
                            Admin Dashboard
                        </Link>
                    )}
                </nav>

                <div className="dashboard-user">
                    <div className="user-avatar">
                        {user?.username?.charAt(0).toUpperCase() || "U"}
                    </div>

                    <div className="user-details">
                        <strong>{user?.username || "User"}</strong>
                        <span>
                            {user?.role === "admin" ? "Administrator" : "Library Member"}
                        </span>
                    </div>

                    <button
                        className="logout-button"
                        onClick={handleLogout}
                    >
                        Logout
                    </button>
                </div>
            </header>

            <main className="dashboard-main">
                <section className="dashboard-welcome">
                    <div>
                        <span className="welcome-label">
                            YOUR PERSONAL LIBRARY
                        </span>

                        <h1>
                            Welcome back, {user?.username || "Reader"}!
                        </h1>

                        <p>
                            Discover your next great read and keep track
                            of your library activity.
                        </p>
                    </div>

                    <div className="welcome-decoration">
                        📖
                    </div>
                </section>

                {error && (
                    <div className="dashboard-message error-message">
                        {error}
                    </div>
                )}

                {success && (
                    <div className="dashboard-message success-message">
                        {success}
                    </div>
                )}

                <section className="dashboard-stats">
                    <div className="stat-card">
                        <div className="stat-icon purple-icon">📚</div>
                        <div>
                            <span>Total Titles</span>
                            <h2>{books.length}</h2>
                            <p>Books in the catalogue</p>
                        </div>
                    </div>

                    <div className="stat-card">
                        <div className="stat-icon green-icon">✓</div>
                        <div>
                            <span>Available Copies</span>
                            <h2>{availableCopies}</h2>
                            <p>Ready to be borrowed</p>
                        </div>
                    </div>

                    <div className="stat-card">
                        <div className="stat-icon orange-icon">📖</div>
                        <div>
                            <span>Active Borrowings</span>
                            <h2>{activeBorrowings}</h2>
                            <p>Your current borrowed books</p>
                        </div>
                    </div>
                </section>

                <section className="book-section">
                    <div className="book-section-heading">
                        <div>
                            <span className="section-label">
                                EXPLORE THE COLLECTION
                            </span>

                            <h2>Book Catalogue</h2>

                            <p>
                                Find a book, explore a new topic and
                                start reading.
                            </p>
                        </div>

                        <div className="catalogue-actions">
                            <input
                                type="search"
                                placeholder="Search title, author, ISBN..."
                                value={search}
                                onChange={(e) => setSearch(e.target.value)}
                            />

                            <button
                                className="refresh-button"
                                onClick={loadDashboard}
                                disabled={loading}
                            >
                                ↻ Refresh
                            </button>
                        </div>
                    </div>

                    {filteredBooks.length === 0 ? (
                        <div className="empty-message">
                            <span>📚</span>
                            <h3>No books found</h3>
                            <p>
                                {search
                                    ? "Try another search term."
                                    : "There are currently no books in the catalogue."}
                            </p>
                        </div>
                    ) : (
                        <div className="book-grid">
                            {filteredBooks.map((book) => (
                                <article
                                    className="book-card"
                                    key={book.id}
                                >
                                    <div className="book-card-top">
                                        <div className="book-cover">
                                            📖
                                        </div>

                                        <span
                                            className={
                                                Number(book.available_copies) > 0
                                                    ? "availability available"
                                                    : "availability unavailable"
                                            }
                                        >
                                            {Number(book.available_copies) > 0
                                                ? "Available"
                                                : "Out of stock"}
                                        </span>
                                    </div>

                                    <div className="book-information">
                                        <span className="book-category">
                                            {book.category}
                                        </span>

                                        <h3>{book.title}</h3>

                                        <p className="book-author">
                                            By {book.author}
                                        </p>

                                        <div className="book-meta">
                                            <span>ISBN</span>
                                            <strong>{book.isbn}</strong>
                                        </div>

                                        <div className="book-meta">
                                            <span>Available copies</span>
                                            <strong>
                                                {book.available_copies}
                                            </strong>
                                        </div>

                                        <button
                                            className="borrow-button"
                                            disabled={
                                                Number(book.available_copies) < 1 ||
                                                borrowingId !== null
                                            }
                                            onClick={() => handleBorrow(book.id)}
                                        >
                                            {borrowingId === book.id
                                                ? "Borrowing..."
                                                : Number(book.available_copies) > 0
                                                    ? "Borrow This Book →"
                                                    : "Currently Unavailable"}
                                        </button>
                                    </div>
                                </article>
                            ))}
                        </div>
                    )}
                </section>
            </main>

            <footer className="dashboard-footer">
                <Link to="/" className="footer-brand">
                    📚 LibraHub
                </Link>

                <p>Your library, simplified.</p>

                <span>
                    © {new Date().getFullYear()} LibraHub
                </span>
            </footer>
        </div>
    );
}

export default Dashboard;