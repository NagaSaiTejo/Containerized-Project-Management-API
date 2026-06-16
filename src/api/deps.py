from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from src.database.database import get_db
from src.core.config import settings
from src.database.repository import UserRepository
from src.database.models import User
from src.core.exceptions import UnauthorizedException

security = HTTPBearer()

def get_current_user(
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials = Depends(security)
) -> User:
    try:
        payload = jwt.decode(token.credentials, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise UnauthorizedException(detail="Could not validate credentials")
    except JWTError:
        raise UnauthorizedException(detail="Could not validate credentials")
    
    user_repo = UserRepository(db)
    user = user_repo.get_user_by_id(int(user_id))
    if user is None:
        raise UnauthorizedException(detail="User not found")
    return user
