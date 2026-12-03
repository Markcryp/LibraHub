# 📚 LibraHub — Personal Library Management System

### A Full-Stack Web Application for Modern Library Management

**LibraHub** is a full-stack Personal Library Management System designed to simplify the management of books, users, borrowing activities and returns.

Built using **React, Flask and PostgreSQL**, the application provides an intuitive interface for readers and a dedicated administration dashboard for managing library operations.

---

## 🌟 Features

### 👤 User Management
- User registration and login.
- Secure password hashing.
- Session-based authentication.
- User-specific dashboard.
- Role-based access control.

### 📖 Book Management
- Browse the complete book catalogue.
- Search books by title, author, category and ISBN.
- View book availability.
- Add new books.
- Edit existing book information.
- Delete books when permitted.

### 📚 Borrowing Management
- Borrow available books.
- Automatically update available book copies.
- Track borrowing history.
- View borrowing and due dates.
- Return borrowed books.
- Prevent duplicate active borrowing of the same book by a user.

### 🛡️ Security
- Password hashing.
- CSRF protection.
- HTTP-only session cookies.
- Protected API endpoints.
- Administrator-only operations.
- Environment-based configuration.
- Restricted Cross-Origin Resource Sharing (CORS).

### 🧪 Automated Testing
- Authentication tests.
- Book management tests.
- Borrowing and return tests.
- Security and CSRF tests.

**Latest test result: 33 tests passed.**

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| React | Frontend user interface |
| Vite | Frontend development and build tooling |
| JavaScript | Frontend functionality |
| CSS | Application styling |
| React Router | Frontend navigation |
| Axios | API communication |
| Python | Backend programming |
| Flask | REST API framework |
| PostgreSQL | Relational database |
| Flask-SQLAlchemy | Database ORM |
| Flask-Migrate | Database migrations |
| Flask-WTF | CSRF protection |
| Pytest | Automated testing |
| Git & GitHub | Version control |

---

## 🏗️ Application Architecture

LibraHub follows a client-server architecture.

```text
             LIBRAHUB
                 |
       React Frontend (Vite)
                 |
          Axios HTTP Requests
                 |
          Flask REST API
                 |
          SQLAlchemy ORM
                 |
           PostgreSQL
```

The frontend communicates with the Flask backend through REST API endpoints. The backend handles authentication, authorization, validation, database operations and business logic.

---

## 📂 Project Structure

```text
personal-library-system/
│
├── backend/
│   ├── app/
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── book.py
│   │   │   └── borrowing.py
│   │   │
│   │   ├── routes/
│   │   │   ├── auth.py
│   │   │   ├── books.py
│   │   │   ├── borrowings.py
│   │   │   └── decorators.py
│   │   │
│   │   ├── __init__.py
│   │   └── extensions.py
│   │
│   ├── migrations/
│   ├── tests/
│   ├── config.py
│   ├── run.py
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── App.css
│   │
│   ├── public/
│   ├── package.json
│   └── index.html
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3
- Node.js and npm
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Markcryp/LibraHub.git
cd LibraHub
```

### 2. Set Up the Backend

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the environment on Linux:

```bash
source venv/bin/activate
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the backend directory.

```env
SECRET_KEY=your-secure-secret-key
DATABASE_URL=postgresql://username:password@localhost:5432/personal_library
```

Replace the example values with your actual configuration.

**Important:** Never upload your real `.env` file or database credentials to GitHub.

### 4. Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE personal_library;
```

Configure the database connection in your `.env` file.

Run database migrations:

```bash
flask db upgrade
```

### 5. Run the Backend

From the backend directory:

```bash
python run.py
```

Backend URL:

http://127.0.0.1:5000

### 6. Set Up the Frontend

Open another terminal and navigate to the frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Frontend URL:

http://localhost:5173

---

## 🔌 API Documentation

### Authentication Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register` | Register a new user |
| POST | `/api/auth/login` | Authenticate a user |
| POST | `/api/auth/logout` | Log out |
| GET | `/api/auth/me` | Get authenticated user |
| GET | `/api/auth/csrf` | Generate CSRF token |

### Book Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/books` | Retrieve all books |
| GET | `/api/books/:id` | Retrieve a specific book |
| POST | `/api/books` | Add a book (Admin) |
| PUT | `/api/books/:id` | Update a book (Admin) |
| DELETE | `/api/books/:id` | Delete a book (Admin) |

### Borrowing Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/borrowings` | Borrow a book |
| GET | `/api/borrowings/my` | Retrieve personal borrowings |
| GET | `/api/borrowings` | Retrieve all borrowings (Admin) |
| POST | `/api/borrowings/:id/return` | Return a borrowed book |

---

## 🧪 Running Automated Tests

Navigate to the backend:

```bash
cd backend
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

Run the test suite:

```bash
pytest -v
```

The current automated test suite contains **33 passing tests** covering authentication, book management, borrowing operations and security.

Tests use an isolated SQLite database rather than modifying the development PostgreSQL database.

---

## 📊 Project Status

**Current milestone: Core application completed; deployment preparation underway.**

- [x] Project structure and environment setup
- [x] PostgreSQL database configuration
- [x] User, Book and Borrowing models
- [x] Database migrations
- [x] User registration and login
- [x] Session-based authentication
- [x] Role-based authorization
- [x] Book management API
- [x] Borrowing and return API
- [x] React frontend
- [x] User dashboard
- [x] Administrator dashboard
- [x] Search functionality
- [x] CSRF protection
- [x] Automated backend testing
- [x] Project documentation
- [ ] Production deployment

---

## 🚀 Future Enhancements

Potential improvements include:

- Email notifications for upcoming due dates.
- Book cover image uploads.
- Advanced library analytics and reports.
- Pagination for large book collections.
- Password reset functionality.
- Improved administrator reporting.
- Production hosting and deployment.

---

## 👨‍💻 Author

**Mark Njau Mungai**

GitHub: [@Markcryp](https://github.com/Markcryp)

Project: [LibraHub](https://github.com/Markcryp/LibraHub)

---

## 📄 License

This project is developed for educational and portfolio purposes. A formal open-source license can be added when the distribution terms are decided.

---

⭐ **If you find LibraHub interesting, feel free to explore the project and follow its development!**