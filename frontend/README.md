# 📚 LibraHub — Personal Library Management System

**A modern full-stack library management platform built with React, Flask, and PostgreSQL.**

LibraHub is a web-based application designed to simplify library operations by providing a centralized platform for managing books, users, borrowing activities, and returns.

It features separate experiences for ordinary users and administrators, secure session-based authentication, and a RESTful API connecting the frontend to the backend.

---

## ✨ Features

### 👤 User Features
- User registration and login.
- Secure session-based authentication.
- Browse the available book catalogue.
- Search books by title, author, category, or ISBN.
- Borrow available books.
- View personal borrowing history.
- Return borrowed books.
- Track borrowing and return statuses.

### 🛡️ Administrator Features
- Dedicated administrator dashboard.
- Add new books to the library.
- Update existing book information.
- Delete books when permitted.
- View the book catalogue.
- Monitor total books and available copies.
- Monitor borrowed copies.

### 🔐 Security Features
- Password hashing.
- Role-based access control.
- Protected API endpoints.
- CSRF protection using Flask-WTF.
- HTTP-only session cookies.
- Configurable session lifetime.
- Environment-based configuration.
- Restricted frontend/backend CORS access.

### 🧪 Testing
- Automated backend tests using pytest.
- Authentication tests.
- Book management tests.
- Borrowing and returning tests.
- Security and CSRF tests.

**Current test result: 33 tests passed.**

---

## 🛠️ Technologies Used

| Area | Technology |
|---|---|
| Frontend | React |
| Frontend tooling | Vite |
| Styling | CSS |
| API communication | Axios |
| Routing | React Router |
| Backend | Python |
| Backend framework | Flask |
| Database | PostgreSQL |
| ORM | Flask-SQLAlchemy |
| Database migrations | Flask-Migrate |
| Authentication | Flask sessions |
| Security | Flask-WTF |
| Testing | Pytest |
| Version control | Git |

---

## 📁 Project Structure

```text
personal-library-system/
│
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routes/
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

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd personal-library-system
```

### 2. Backend setup

Navigate to the backend:

```bash
cd backend
```

Create and activate a Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file inside the `backend/` directory.

```env
SECRET_KEY=your-secure-secret-key
DATABASE_URL=postgresql://username:password@localhost:5432/personal_library
```

Replace the example values with your own local database credentials.

**Never commit your `.env` file to GitHub.**

### 4. Set up PostgreSQL

Create a PostgreSQL database and configure the database connection in your `.env` file.

Example:

```sql
CREATE DATABASE personal_library;
```

Run database migrations:

```bash
flask db upgrade
```

### 5. Start the Flask backend

From the `backend/` directory:

```bash
python run.py
```

Backend address:

`http://127.0.0.1:5000`

### 6. Frontend setup

Open another terminal:

```bash
cd frontend
```

Install frontend dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm run dev
```

Frontend address:

`http://localhost:5173`

---

## 🔌 API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register` | Register a user |
| POST | `/api/auth/login` | Log in |
| POST | `/api/auth/logout` | Log out |
| GET | `/api/auth/me` | Get current user |
| GET | `/api/auth/csrf` | Get CSRF token |

### Books

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/books` | Get all books |
| GET | `/api/books/:id` | Get a specific book |
| POST | `/api/books` | Add a book (admin) |
| PUT | `/api/books/:id` | Update a book (admin) |
| DELETE | `/api/books/:id` | Delete a book (admin) |

### Borrowings

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/borrowings` | Borrow a book |
| GET | `/api/borrowings/my` | View personal borrowings |
| GET | `/api/borrowings` | View all borrowings (admin) |
| POST | `/api/borrowings/:id/return` | Return a borrowed book |

---

## 🧪 Running Tests

Navigate to the backend:

```bash
cd backend
source venv/bin/activate
```

Run the automated test suite:

```bash
pytest -v
```

The current test suite contains **33 passing tests** covering authentication, book management, borrowing operations, and security.

---

## 🚧 Project Status

**Development milestone reached — deployment preparation underway.**

- [x] Backend application setup
- [x] PostgreSQL database integration
- [x] User and book models
- [x] Borrowing management
- [x] User authentication
- [x] Role-based authorization
- [x] Book management API
- [x] Borrowing API
- [x] React frontend
- [x] User dashboard
- [x] Administrator dashboard
- [x] CSRF protection
- [x] Automated backend testing
- [ ] Production deployment
- [ ] Live hosting

---

## 🔮 Future Improvements

- Email notifications for borrowing and due dates.
- Book cover image uploads.
- Advanced reporting and analytics.
- Pagination for large book collections.
- Password reset functionality.
- Deployment to a production hosting platform.

---

## 👨‍💻 Author

**Mark Njau Mungai**

Full-Stack Software Development Project

---

## 📄 License

This project is available for educational and portfolio purposes. A formal open-source license can be added when distribution terms are decided.