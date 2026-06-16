from sqlalchemy.orm import Session
from src.database.repository import UserRepository
from src.api.schemas import UserCreate
from src.core.security import get_password_hash, verify_password, create_access_token
from src.core.exceptions import BadRequestException, UnauthorizedException

class AuthService:
    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)

    def register_user(self, user_in: UserCreate):
        user = self.user_repo.get_user_by_email(user_in.email)
        if user:
            raise BadRequestException(detail="Email already registered")
        
        hashed_password = get_password_hash(user_in.password)
        new_user = self.user_repo.create_user(email=user_in.email, hashed_password=hashed_password)
        return new_user

    def authenticate_user(self, user_in: UserCreate):
        user = self.user_repo.get_user_by_email(user_in.email)
        if not user or not verify_password(user_in.password, user.hashed_password):
            raise UnauthorizedException(detail="Incorrect email or password")
        
        access_token = create_access_token(subject=user.id)
        return {"access_token": access_token, "token_type": "bearer"}
