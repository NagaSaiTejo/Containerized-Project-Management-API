from fastapi import APIRouter, Depends
from src.api.schemas import UserResponse
from src.api.deps import get_current_user
from src.database.models import User

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me", response_model=UserResponse)
def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user
