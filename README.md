# Containerized Project Management API

A robust, containerized RESTful API for project and task management built with Python, FastAPI, SQLAlchemy, PostgreSQL, and Docker.

## Features
- **RESTful API**: Structured endpoints with clear JSON requests and responses.
- **Database**: PostgreSQL integration via SQLAlchemy ORM.
- **Architecture**: Repository pattern to decouple data access logic from business logic.
- **Authentication**: JWT-based secure user authentication and authorization using bcrypt.
- **Dockerized**: Easy setup and consistent environments via Docker and Docker Compose.
- **Testing**: Unit and integration tests included with pytest.

## Project Structure
```
. # Project Root
├── src/
│   ├── api/ # API endpoints and schemas
│   ├── core/ # Security, exceptions, configuration
│   ├── database/ # ORM models, repository, database session
│   ├── services/ # Business logic
│   └── main.py # FastAPI application setup
├── tests/ # Unit and integration tests
├── Dockerfile # FastAPI Docker image setup
├── docker-compose.yml # Orchestration of API and DB
├── .env.example # Environment template
├── requirements.txt # Python dependencies
└── README.md
```

## Getting Started

### 1. Prerequisites
- Docker
- Docker Compose

### 2. Environment Configuration
Copy the `.env.example` file to `.env`:
```bash
cp .env.example .env
```
*(You can modify values as needed, or leave them as default for local development).*

### 3. Run the Application
Start the containers using Docker Compose:
```bash
docker-compose up --build -d
```
This will start both the PostgreSQL database and the FastAPI application on port 8000. 
**Note:** The application will automatically seed the database with a test user and project on first startup.
- **Test Email**: `test@example.com`
- **Test Password**: `testpassword123`

### 4. Access API Documentation
FastAPI provides automatic interactive documentation via Swagger UI. Once running, access it at:
[http://localhost:8000/docs](http://localhost:8000/docs)

You can use the "Authorize" button in Swagger to authenticate using the seeded credentials or create a new user.

### 5. Running Tests
You can run the full test suite using `pytest`. The simplest way is to run tests locally (which uses an SQLite in-memory database configuration):
```bash
# In your local virtual environment:
pip install -r requirements.txt
pytest
```
Or you can execute it inside the Docker container:
```bash
docker-compose exec api pytest
```

## API Endpoints

### Auth
- `POST /api/auth/register`: Create a new user.
- `POST /api/auth/login`: Authenticate and receive a JWT.
- `GET /api/users/me`: Get current authenticated user details.

### Projects
*(Requires Bearer JWT Authorization)*
- `GET /api/projects`: List projects owned by the user.
- `POST /api/projects`: Create a new project.
- `GET /api/projects/{id}`: Get a specific project.
- `PUT /api/projects/{id}`: Update a specific project.
- `DELETE /api/projects/{id}`: Delete a project and its tasks.

### Tasks
*(Requires Bearer JWT Authorization)*
- `GET /api/projects/{projectId}/tasks`: List tasks for a project.
- `POST /api/projects/{projectId}/tasks`: Create a task in a project.
- `GET /api/tasks/{id}`: Get task details.
- `PUT /api/tasks/{id}`: Update task details.
- `DELETE /api/tasks/{id}`: Delete a task.
