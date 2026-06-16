import pytest
from src.services.auth_service import AuthService
from src.api.schemas import UserCreate
from src.core.exceptions import BadRequestException, UnauthorizedException

def test_register_user(db):
    auth_service = AuthService(db)
    user_in = UserCreate(email="newuser@example.com", password="password123")
    user = auth_service.register_user(user_in)
    assert user.email == "newuser@example.com"
    assert user.id is not None

def test_register_duplicate_user(db):
    auth_service = AuthService(db)
    user_in = UserCreate(email="newuser@example.com", password="password123")
    with pytest.raises(BadRequestException):
        auth_service.register_user(user_in)

def test_authenticate_user_success(db):
    auth_service = AuthService(db)
    user_in = UserCreate(email="newuser@example.com", password="password123")
    token = auth_service.authenticate_user(user_in)
    assert "access_token" in token

def test_authenticate_user_fail(db):
    auth_service = AuthService(db)
    user_in = UserCreate(email="newuser@example.com", password="wrongpassword")
    with pytest.raises(UnauthorizedException):
        auth_service.authenticate_user(user_in)
