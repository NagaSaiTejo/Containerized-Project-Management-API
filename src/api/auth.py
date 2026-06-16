from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from src.api.schemas import UserCreate, UserResponse, Token
from src.database.database import get_db
from src.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    return auth_service.register_user(user_in)

@router.post("/login", response_model=Token, status_code=status.HTTP_200_OK)
def login(user_in: UserCreate, db: Session = Depends(get_db)):
    auth_service = AuthService(db)
    return auth_service.authenticate_user(user_in)
