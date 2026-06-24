# 📚 Library Management API

A RESTful Library Management API built with FastAPI, SQLAlchemy, and SQLite. This project enables efficient management of books, members, and library transactions through a set of well-structured API endpoints.

## 🚀 Features

### 📖 Book Management
- Add a new book
- View all books
- View a specific book by ID
- Update book details
- Delete a book
- Search books by title
- Pagination support

### 👥 Member Management
- Register a new member
- View all members
- View member details

### 🔄 Library Transactions
- Issue books to members
- Return issued books
- Track issued books

### 📄 API Documentation
- Interactive Swagger UI documentation
- Easy API testing and exploration

---

## 🛠️ Tech Stack

- **Backend:** FastAPI
- **Database:** SQLite
- **ORM:** SQLAlchemy
- **Validation:** Pydantic
- **Server:** Uvicorn

---

## 📂 Project Structure

```text
library_management_api/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
├── README.md
└── library.db
```

---

## ⚙️ Installation

```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python -m uvicorn main:app --reload
```

Server will start at:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 📌 API Endpoints

### Books

| Method | Endpoint | Description |
|----------|----------|----------|
| POST | /books | Add a book |
| GET | /books | Get all books |
| GET | /books/{id} | Get book by ID |
| PUT | /books/{id} | Update book |
| DELETE | /books/{id} | Delete book |
| GET | /search | Search books |
| GET | /books?skip=0&limit=10 | Pagination |

### Members

| Method | Endpoint |
|----------|----------|
| POST | /members |
| GET | /members |
| GET | /members/{id} |

### Transactions

| Method | Endpoint |
|----------|----------|
| POST | /issue |
| POST | /return/{book_id} |
| GET | /issued-books |

---

## 🧪 Sample Book Payload

```json
{
  "title": "Python Programming",
  "author": "John Smith",
  "category": "Programming",
  "available_copies": 5
}
```

---

## 🎯 Key Learning Outcomes

- REST API Development
- CRUD Operations
- Database Integration with SQLAlchemy
- FastAPI Routing and Validation
- Pagination Implementation
- Search Functionality
- API Documentation using Swagger

---

⭐ If you found this project useful, consider giving it a star!