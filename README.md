# 📝 Flask Todo API

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Flask](https://img.shields.io/badge/Flask-2.3%2B-green)
![JWT](https://img.shields.io/badge/Auth-JWT-red)
![License](https://img.shields.io/badge/License-MIT-grey)

A robust RESTful API for managing tasks (Todo list). This project demonstrates a clean architecture using **Flask Blueprints**, secure authentication with **JWT**, and data validation using **Marshmallow**.

## 🚀 Features

* **User Authentication:** Secure Registration and Login using JWT (JSON Web Tokens).
* **CRUD Operations:** Create, Read, Update, and Delete tasks.
* **Data Validation:** Request payload validation using `Marshmallow` schemas.
* **Security:** Password hashing with `Passlib` (pbkdf2_sha256).
* **Access Control:** Users can only access and manage their own tasks.
* **Database:** SQLite with SQLAlchemy ORM.

## 🛠️ Tech Stack

* **Framework:** Flask
* **Database:** SQLAlchemy (SQLite)
* **Authentication:** Flask-JWT-Extended
* **Serialization:** Marshmallow
* **Hashing:** Passlib

## ⚙️ Installation & Setup

Follow these steps to run the project locally:

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/Ssserhiyyy/Todo_api.git](https://github.com/Ssserhiyyy/Todo_api.git)
    cd Todo_api
    ```

2.  **Create a virtual environment:**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application:**
    ```bash
    python app.py
    ```
    The server will start at `http://127.0.0.1:5000`.

## 📚 API Documentation

### Authentication

| Method | Endpoint    | Description             | Request Body (JSON)          |
| :----- | :---------- | :---------------------- | :--------------------------- |
| POST   | `/register` | Register a new user     | `{"username": "bob", "password": "123"}` |
| POST   | `/login`    | Login & get JWT Token   | `{"username": "bob", "password": "123"}` |

### Tasks (Todos)

⚠️ **Note:** All Todo endpoints require the `Authorization` header:
`Authorization: Bearer <YOUR_TOKEN>`

| Method | Endpoint           | Description             | Request Body (JSON) |
| :----- | :----------------- | :---------------------- | :------------------ |
| GET    | `/todos`           | Get all my tasks        | - |
| POST   | `/todos`           | Create a new task       | `{"title": "Buy milk"}` |
| PUT    | `/todos/<id>`      | Update task             | `{"title": "New title", "completed": true}` |
| DELETE | `/todos/<id>`      | Delete task             | - |

## 📂 Project Structure

```text
todo_api/
│
├── models/          # Database models (User, Todo)
├── routes/          # API endpoints (Auth, Todos) via Blueprints
├── app.py           # Application entry point & config
├── database.py      # Database instance
├── schemas.py       # Marshmallow schemas for validation
└── requirements.txt # Project dependencies
