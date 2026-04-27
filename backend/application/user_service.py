from application.models.user import UserCreate, UserResponse, UserLogin
from util.security import hash_password, verify_password
from persistence.user_repository import UserRepository

from typing import List, Optional


class UserService:
    """Service layer that contains business logic and coordinates repository operations"""

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def register_user(self, user: UserCreate) -> UserResponse:
        """Create a new user with business validation"""
        # Business validation
        if not user.email:
            raise ValueError("Email cannot be empty")
        if user.password != user.confirm_password:
            raise ValueError("Password and confirmation password do not match")
        if self.user_repository.get_user_by_email(user.email):
            raise ValueError("Email already exists")

        hashed_password = hash_password(user.password)
        return self.user_repository.create_user(user.email, hashed_password)

    def login(self, user: UserLogin) -> Optional[UserResponse]:
        """User login with email and password"""
        is_user = self.user_repository.get_user_by_email(user.email)
        if not is_user:
            raise ValueError("Email or password is incorrect")
        if not verify_password(user.password, is_user.password):
            raise ValueError("Email or password is incorrect")
        return UserResponse.model_validate(is_user)

    def get_user_by_id(self, user_id: int) -> UserResponse:
        """Get user by ID with business validation"""
        if user_id <= 0:
            raise ValueError("User ID must be a positive integer")

        user = self.user_repository.get_user_by_id(user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")

        return user
