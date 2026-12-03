import { Link } from "react-router-dom";
import "./Home.css";

function Home() {
    return (
        <div className="home-page">
            <header className="home-header">
                <Link to="/" className="home-logo">
                    <span className="logo-icon">📚</span>
                    <span>Libra<span className="logo-highlight">Hub</span></span>
                </Link>

                <nav className="home-nav">
                    <a href="#features">Features</a>
                    <a href="#about">About</a>
                    <Link to="/login" className="nav-login">
                        Login
                    </Link>
                    <Link to="/register" className="nav-register">
                        Get Started
                    </Link>
                </nav>
            </header>

            <main>
                <section className="home-hero">
                    <div className="hero-content">
                        <span className="hero-label">
                            YOUR LIBRARY, SIMPLIFIED
                        </span>

                        <h1>
                            Discover, borrow and manage books
                            <span> all in one place.</span>
                        </h1>

                        <p>
                            Welcome to LibraHub, a smarter way to manage your
                            library. Explore available books, keep track of
                            your borrowings and enjoy a simpler reading
                            experience.
                        </p>

                        <div className="hero-actions">
                            <Link to="/register" className="hero-primary">
                                Create an account
                                <span>→</span>
                            </Link>

                            <Link to="/login" className="hero-secondary">
                                Sign in to your account
                            </Link>
                        </div>

                        <div className="hero-trust">
                            <span>✓ Easy book discovery</span>
                            <span>✓ Simple borrowing</span>
                            <span>✓ Track return dates</span>
                        </div>
                    </div>

                    <div className="hero-visual">
                        <div className="hero-decoration decoration-one"></div>
                        <div className="hero-decoration decoration-two"></div>

                        <div className="book-showcase">
                            <div className="showcase-top">
                                <span>YOUR DIGITAL LIBRARY</span>
                                <span className="showcase-dot"></span>
                            </div>

                            <div className="book-stack">
                                <div className="showcase-book book-one">
                                    <span>THE ART OF</span>
                                    <strong>LEARNING</strong>
                                    <small>Grow every day</small>
                                </div>

                                <div className="showcase-book book-two">
                                    <span>THE WORLD OF</span>
                                    <strong>KNOWLEDGE</strong>
                                    <small>Explore more</small>
                                </div>

                                <div className="showcase-book book-three">
                                    <span>BUILD YOUR</span>
                                    <strong>FUTURE</strong>
                                    <small>One page at a time</small>
                                </div>
                            </div>

                            <div className="showcase-bottom">
                                <span>Read. Learn. Grow.</span>
                                <span>📖</span>
                            </div>
                        </div>
                    </div>
                </section>

                <section className="home-features" id="features">
                    <div className="section-heading">
                        <span>WHAT YOU CAN DO</span>
                        <h2>Everything your library needs</h2>
                        <p>
                            Useful tools that make managing and enjoying
                            your library easier.
                        </p>
                    </div>

                    <div className="feature-grid">
                        <article className="feature-card">
                            <div className="feature-icon">🔎</div>
                            <h3>Discover Books</h3>
                            <p>
                                Browse the book collection and search by
                                title, author or ISBN to find your next read.
                            </p>
                        </article>

                        <article className="feature-card">
                            <div className="feature-icon">📚</div>
                            <h3>Borrow Books</h3>
                            <p>
                                Borrow available books and keep track of
                                your active borrowing records.
                            </p>
                        </article>

                        <article className="feature-card">
                            <div className="feature-icon">📅</div>
                            <h3>Track Due Dates</h3>
                            <p>
                                View borrowing deadlines and monitor
                                return dates so you stay on track.
                            </p>
                        </article>

                        <article className="feature-card">
                            <div className="feature-icon">⚙️</div>
                            <h3>Manage the Library</h3>
                            <p>
                                Administrators can add, update and remove
                                books and manage available copies.
                            </p>
                        </article>
                    </div>
                </section>

                <section className="home-about" id="about">
                    <div className="about-icon">📖</div>

                    <div>
                        <span>ABOUT LIBRAHUB</span>
                        <h2>A better way to experience your library.</h2>
                        <p>
                            LibraHub brings book discovery, borrowing and
                            library administration into one convenient
                            platform. Whether you're a reader or an
                            administrator, everything you need is just a
                            few clicks away.
                        </p>
                    </div>

                    <Link to="/register" className="about-button">
                        Join LibraHub →
                    </Link>
                </section>
            </main>

            <footer className="home-footer">
                <Link to="/" className="footer-logo">
                    📚 LibraHub
                </Link>

                <p>
                    Making library management simpler, one book at a time.
                </p>

                <span>© {new Date().getFullYear()} LibraHub. All rights reserved.</span>
            </footer>
        </div>
    );
}

export default Home;