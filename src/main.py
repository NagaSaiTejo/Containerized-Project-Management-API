from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from src.api import auth, users, projects, tasks
from src.database.database import engine, SessionLocal
from src.database.models import Base
from src.core.exceptions import NotFoundException, UnauthorizedException, ForbiddenException, BadRequestException

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Project Management API")

# Custom Exception Handlers
@app.exception_handler(NotFoundException)
async def not_found_exception_handler(request, exc):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})

@app.exception_handler(UnauthorizedException)
async def unauthorized_exception_handler(request, exc):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail}, headers=exc.headers)

@app.exception_handler(ForbiddenException)
async def forbidden_exception_handler(request, exc):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})

@app.exception_handler(BadRequestException)
async def bad_request_exception_handler(request, exc):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(status_code=400, content={"detail": "Invalid request body or parameters", "errors": exc.errors()})

app.include_router(auth.router, prefix="/api")
app.include_router(users.router, prefix="/api")
app.include_router(projects.router, prefix="/api")
app.include_router(tasks.router, prefix="/api")

@app.on_event("startup")
def startup_event():
    # Seed database
    from src.database.repository import UserRepository, ProjectRepository
    from src.core.security import get_password_hash
    db = SessionLocal()
    try:
        user_repo = UserRepository(db)
        project_repo = ProjectRepository(db)
        
        test_email = "test@example.com"
        if not user_repo.get_user_by_email(test_email):
            print("Seeding database...")
            hashed_pw = get_password_hash("testpassword123")
            user = user_repo.create_user(email=test_email, hashed_password=hashed_pw)
            project_repo.create_project(name="Test Project", description="A project for testing", owner_id=user.id)
            print("Database seeded successfully.")
    except Exception as e:
        print(f"Error during database seeding: {e}")
    finally:
        db.close()
