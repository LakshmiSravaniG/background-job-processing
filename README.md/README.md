# Background Job Processing System

A backend service built using FastAPI that allows users to submit jobs for asynchronous processing and track their status.

---

## 📌 Features

- Create background jobs
- Unique job ID for each task
- Track job status (pending, in_progress, completed)
- Asynchronous processing using FastAPI BackgroundTasks
- Simulated delay (5–10 seconds)
- Error handling for invalid job IDs
- SQLite database integration
- Interactive API documentation (Swagger UI)
- Postman collection included

## 🛠️ Tech Stack

- FastAPI
- Python
- SQLAlchemy
- SQLite
- Uvicorn

## 📁 Project Structure

background_job_system/
│
├── app/
│ ├── main.py # API routes
│ ├── models.py # Database models
│ ├── schemas.py # Pydantic schemas
│ ├── database.py # DB connection
│ ├── crud.py # DB operations
│ └── worker.py # Background job logic
│
├── jobs.db # SQLite database
├── requirements.txt
└── README.md

## ⚙️ Installation & Setup

### 1. Clone the repository

git clone <your-repo-link>
cd background_job_system

### 2. Create virtual environment

python -m venv venv
Activate: venv\Scripts\activate # Windows

### 3. Install dependencies

pip install -r requirements.txt

---

## ▶️ Running the Application

uvicorn app.main:app --reload

## Swagger

Open browser:
👉 http://127.0.0.1:8000/docs

---

## Postman

## 📬 API Endpoints

### 🔹 Create Job

POST `/jobs`

GET `/jobs/{job_id}`

postman_collection.json

## 📸 Screenshots

![Swagger UI](../swagger1.png)
![Swagger UI](../swagger2.png)
![Swagger UI](../swagger3.png)
