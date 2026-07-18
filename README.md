# TODO Web Application - Backend API

This is the backend server for the TODO web application, built with **Python FastAPI** and
**SQLModel** (SQLite). It provides a robust RESTful API with full CRUD functionality, validation,
data filtering, searching, and sorting.

## 🚀 Features

- **Full CRUD Operations**: Create, read, update, and delete tasks.
- **Database Persistence**: Powered by SQLite and SQLModel (no data lost on restart).
- **Advanced Filtering**: Filter tasks by status (`all`, `done`, `undone`).
- **Text Search**: Search tasks by title using text queries.
- **Priority Sorting**: Sort tasks by priority (`1-10`) in ascending (`asc`) or descending (`desc`)
  order.
- **Input Validation**: Strict type checking and priority validation (1 to 10) powered by Pydantic
  (via SQLModel).
- **Auto-generated Documentation**: Interactive API docs via Swagger UI.

---

## 🛠 Tech Stack

- **Framework:** FastAPI
- **ORM / Database Tools:** SQLModel (SQLAlchemy + Pydantic)
- **Database:** SQLite
- **Server:** Uvicorn

---

## 💻 Local Setup & Installation

Follow these steps to run the backend server locally on your machine:

### 1. Clone the repository & Navigate to the directory

```bash
git clone [https://github.com/ulasem/todo-backend.git](https://github.com/ulasem/todo-backend.git)
cd todo-backend

```

### 2. Create and activate a virtual environment

**Windows:**

```bash
python -m venv venv
source venv\Scripts\activate

```

**Mac/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate

```

### 3. Install dependencies

```bash
pip install -r requirements.txt

```

### 4. Run the server

```bash
uvicorn main:app --reload

```

The server will start running at `http://127.0.0.1:8000`.

---

## 📖 API Documentation & Testing

FastAPI automatically generates interactive documentation for the API. Once the server is running,
you can open your browser and explore the endpoints:

- **Swagger UI (Recommended):** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

### Endpoint Overview:

- `GET /tasks/` - Get all tasks (supports query params: `status`, `sort_by`, `search`).
- `POST /tasks/` - Create a new task.
- `PATCH /tasks/{task_id}` - Update task details or toggle completion status.
- `DELETE /tasks/{task_id}` - Remove a specific task.
