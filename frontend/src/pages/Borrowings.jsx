
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";
import "./Borrowings.css";

function Borrowings() {
    const navigate = useNavigate();

    const [borrowings, setBorrowings] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");
    const [message, setMessage] = useState("");
    const [returningId, setReturningId] = useState(null);

    const loadBorrowings = async () => {
        setError("");

        try {
            const response = await api.get("/borrowings/my");

            console.log("BORROWING API RESPONSE:", response.data);

            const data =
                response.data.borrowings ||
                response.data;

            setBorrowings(Array.isArray(data) ? data : []);

        } catch (err) {
            if (err.response?.status === 401) {
                navigate("/login");
                return;
            }

            setError(
                err.response?.data?.error ||
                err.response?.data?.message ||
                "Unable to load your borrowing history."
            );
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        loadBorrowings();
    }, []);

    const handleReturn = async (borrowingId) => {
        const confirmed = window.confirm(
            "Are you sure you want to return this book?"
        );

        if (!confirmed) return;

        setReturningId(borrowingId);
        setError("");
        setMessage("");

        try {
            await api.post(`/borrowings/${borrowingId}/return`);

            setMessage("Book returned successfully!");

            await loadBorrowings();

        } catch (err) {
            setError(
                err.response?.data?.error ||
                err.response?.data?.message ||
                "Unable to return this book."
            );
        } finally {
            setReturningId(null);
        }
    };

    const formatDate = (dateValue) => {
        if (!dateValue) return "Not available";

        const date = new Date(dateValue);

        if (Number.isNaN(date.getTime())) {
            return "Not available";
        }

        return date.toLocaleDateString("en-GB", {
            day: "2-digit",
            month: "short",
            year: "numeric"
        });
    };

    const isOverdue = (borrowing) => {
        if (
            borrowing.status === "returned" ||
            !borrowing.due_date
        ) {
            return false;
        }

        const dueDate = new Date(borrowing.due_date);

        if (Number.isNaN(dueDate.getTime())) {
            return false;
        }

        return dueDate.getTime() < Date.now();
    };

    if (loading) {
        return (
            <div className="borrowings-loading">
                Loading your borrowing history...
            </div>
        );
    }

    return (
        <div className="borrowings-layout">

            <header className="borrowings-header">
                <div>
                    <h2>My Library</h2>
                    <p>My Borrowing History</p>
                </div>

                <button onClick={() => navigate("/dashboard")}>
                    Back to Dashboard
                </button>
            </header>

            <main className="borrowings-main">

                <section className="borrowings-intro">
                    <h1>My Borrowings</h1>
                    <p>
                        View the books you have borrowed and manage
                        your returns.
                    </p>
                </section>

                {error && (
                    <div className="borrowings-error">
                        {error}
                    </div>
                )}

                {message && (
                    <div className="borrowings-success">
                        {message}
                    </div>
                )}

                <section className="borrowings-list">

                    <h2>Borrowing Records</h2>

                    {borrowings.length === 0 ? (

                        <div className="borrowings-empty">
                            <h3>No borrowing records yet</h3>
                            <p>
                                Visit the book catalogue to borrow your
                                first book.
                            </p>

                            <button
                                onClick={() => navigate("/dashboard")}
                            >
                                Browse Books
                            </button>
                        </div>

                    ) : (

                        <div className="borrowings-table-wrapper">
                            <table className="borrowings-table">

                                <thead>
                                    <tr>
                                        <th>Book</th>
                                        <th>Author</th>
                                        <th>Borrow Date</th>
                                        <th>Due Date</th>
                                        <th>Return Date</th>
                                        <th>Status</th>
                                        <th>Action</th>
                                    </tr>
                                </thead>

                                <tbody>
                                    {borrowings.map((borrowing) => {

                                        const book = borrowing.book || {};

                                        const title =
                                            book.title ||
                                            borrowing.book_title ||
                                            `Book #${borrowing.book_id}`;

                                        const author =
                                            book.author ||
                                            borrowing.book_author ||
                                            "Author unavailable";

                                        const overdue = isOverdue(borrowing);

                                        const status = overdue
                                            ? "overdue"
                                            : borrowing.status;

                                        const isActive =
                                            borrowing.status === "borrowed";

                                        return (
                                            <tr key={borrowing.id}>

                                                <td>{title}</td>

                                                <td>{author}</td>

                                                <td>
                                                    {formatDate(
                                                        borrowing.borrow_date
                                                    )}
                                                </td>

                                                <td className={
                                                    overdue ? "overdue-date" : ""
                                                }>
                                                    {formatDate(
                                                        borrowing.due_date
                                                    )}
                                                </td>

                                                <td>
                                                    {formatDate(
                                                        borrowing.return_date
                                                    )}
                                                </td>

                                                <td>
                                                    <span
                                                        className={`borrowing-status ${
                                                            status === "returned"
                                                                ? "returned"
                                                                : overdue
                                                                    ? "overdue"
                                                                    : "active"
                                                        }`}
                                                    >
                                                        {status.toUpperCase()}
                                                    </span>
                                                </td>

                                                <td>
                                                    {isActive ? (
                                                        <button
                                                            className="return-book-button"
                                                            onClick={() =>
                                                                handleReturn(
                                                                    borrowing.id
                                                                )
                                                            }
                                                            disabled={
                                                                returningId ===
                                                                borrowing.id
                                                            }
                                                        >
                                                            {returningId ===
                                                            borrowing.id
                                                                ? "Returning..."
                                                                : "Return Book"}
                                                        </button>
                                                    ) : (
                                                        <span className="returned-label">
                                                            Completed
                                                        </span>
                                                    )}
                                                </td>

                                            </tr>
                                        );
                                    })}
                                </tbody>

                            </table>
                        </div>

                    )}

                </section>

            </main>
        </div>
    );
}

export default Borrowings;
