# 🚀 Background Job Processing System

## 📌 Project Summary

The **Background Job Processing System** is a backend application developed using **FastAPI** that allows users to create and track background jobs asynchronously.

The system enables users to submit long-running tasks without blocking the main API request. Each job is assigned a unique job ID, stored in a SQLite database, processed in the background, and updated with its execution status.

The application uses **FastAPI BackgroundTasks** for asynchronous processing and **SQLAlchemy ORM** for database operations.

The project is deployed on **Render Cloud**, making the API accessible through a live hosted environment.

---

# 🚀 Features

- Create background processing jobs
- Generate unique job IDs automatically
- Store job information in SQLite database
- Process tasks asynchronously using FastAPI BackgroundTasks
- Track job status using job ID
- Update job lifecycle status:
  - Pending
  - In Progress
  - Completed
- Store final processing result
- Handle invalid job IDs with proper error responses
- Interactive API documentation using Swagger UI
- API testing using Postman

---

# 🛠️ Technology Stack

## Backend

- Python
- FastAPI
- Uvicorn

## Database

- SQLite
- SQLAlchemy ORM

## Data Validation

- Pydantic

## API Testing

- Swagger UI
- Postman

## Deployment

- Render Cloud Platform

---

# 🚀 Live Deployment

The application is deployed using **Render**.

## Live API

```
https://your-render-url.onrender.com
```

## Swagger Documentation

```
https://your-render-url.onrender.com/docs
```

The deployed API allows users to:

- Create background jobs
- Monitor job status
- Retrieve completed job results

---

# 🏗️ System Architecture

The following architecture diagram represents the complete workflow of the application:

![Background Job Processing Architecture](screenshot/architecture.png)

### Architecture Flow

1. Client sends a job request using REST API.
2. FastAPI receives the request and creates a job.
3. Job details are stored in SQLite using SQLAlchemy.
4. FastAPI BackgroundTasks triggers the worker process.
5. Worker updates job status during execution.
6. User retrieves the latest job status through API.

---

# 📂 Project Structure

```
background_job_system/

│
├── app/
│
│   ├── main.py
│   │   └── FastAPI application and API endpoints
│   │
│   ├── models.py
│   │   └── SQLAlchemy database models
│   │
│   ├── schemas.py
│   │   └── Pydantic request and response schemas
│   │
│   ├── database.py
│   │   └── Database connection configuration
│   │
│   ├── crud.py
│   │   └── Database CRUD operations
│   │
│   └── worker.py
│       └── Background job processing logic
│
├── jobs.db
│   └── SQLite database
│
├── requirements.txt
│
└── README.md
```

---

# ⚙️ Installation and Setup

## 1. Clone Repository

```bash
git clone <your-repository-link>

cd background_job_system
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application Locally

Start FastAPI server:

```bash
uvicorn app.main:app --reload
```

Application runs at:

```
http://127.0.0.1:8000
```

---

# 📚 API Documentation

FastAPI automatically generates Swagger documentation.

Open:

```
http://127.0.0.1:8000/docs
```

Swagger UI allows testing all API endpoints directly.

---

# 📡 API Endpoints

## 1. Create Job

### Endpoint

```
POST /jobs
```

### Description

Creates a new background job.

Process:

- Creates a job entry
- Generates job ID
- Stores job with `pending` status
- Starts background processing

Example Response:

```json
{
  "id": 1,
  "status": "pending",
  "result": null
}
```

---

## 2. Get Job Status

### Endpoint

```
GET /jobs/{job_id}
```

### Description

Returns the current status and result of a job.

Example Response:

```json
{
  "id": 1,
  "status": "completed",
  "result": "Job 1 completed successfully"
}
```

---

# 🔄 Application Workflow

```
Create Job

    ↓

Status = Pending

    ↓

Background Worker Starts

    ↓

Status = In Progress

    ↓

Processing Completed

    ↓

Status = Completed
```

The worker simulates processing time using a delay before updating the final result.

---

# 🗄️ Database Design

The application contains one database table:

## Jobs Table

| Column | Type    | Description           |
| ------ | ------- | --------------------- |
| id     | Integer | Unique job identifier |
| status | String  | Current job status    |
| result | String  | Processing output     |

---

# ⚠️ Error Handling

The API handles invalid job requests.

Example:

Request:

```
GET /jobs/100
```

Response:

```json
{
  "detail": "Job not found"
}
```

---

# 📸 Screenshots

## Swagger UI - Create Job

![Create Job](screenshot/swagger1.png)

## Swagger UI - Job Status

![Job Status](screenshot/swagger2.png)

## Completed Job Response

![Completed Job](screenshot/swagger3.png)

---

# 🚀 Scope of Improvements

The current system provides basic asynchronous job processing.

Future improvements:

## 1. Advanced Task Queue

Replace FastAPI BackgroundTasks with:

- Celery
- Redis
- RabbitMQ

Benefits:

- Handle large workloads
- Retry failed jobs
- Distributed processing

---

## 2. Database Upgrade

Current:

```
SQLite
```

Future:

```
PostgreSQL / MySQL
```

Benefits:

- Better scalability
- Multiple user support
- Improved performance

---

## 3. Authentication

Add:

- User registration
- JWT authentication
- User-specific job tracking

---

## 4. Additional Job Features

Add:

- Cancel jobs
- Retry failed jobs
- Job priority handling
- Job history tracking

---

## 5. Deployment Improvements

Current:

```
Render Cloud Deployment
```

Future:

- Docker containerization
- AWS deployment
- CI/CD pipeline
- Application monitoring

---

# 🎯 Key Learnings

- Developing REST APIs using FastAPI
- Implementing asynchronous background processing
- Working with SQLAlchemy ORM
- Database integration using SQLite
- API documentation using Swagger
- API testing using Postman
- Cloud deployment using Render
- Designing backend application architecture

---

# 👩‍💻 Author

**Your Name**

Python | FastAPI | REST API Developer
