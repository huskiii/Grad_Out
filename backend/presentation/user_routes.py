from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.database import get_db
from application.user_service import UserService
from application.models.user import UserCreate, UserResponse, UserLogin, AuthResponse

from persistence.user_repository import UserRepository
from util.auth_utils import create_access_token

router = APIRouter()


@router.post("/register", response_model=UserResponse)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    user_repository = UserRepository(db)
    service = UserService(user_repository)
    try:
        result = service.register_user(user)
    except ValueError as e:
        raise HTTPException(401, str(e))
    return result


@router.post("/login", response_model=AuthResponse)
def login(user: UserLogin, db: Session = Depends(get_db)):
    user_repository = UserRepository(db)
    service = UserService(user_repository)
    try:
        result = service.login(user)
        token = create_access_token({"user_id": result.id})
    except ValueError as e:
        raise HTTPException(401, str(e))
    return AuthResponse(user=result, access_token=token)
