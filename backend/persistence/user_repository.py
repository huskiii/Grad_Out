from sqlalchemy.orm import Session
from application.models.user import UserResponse, UserCreate
from database.entities.user import UserEntity
from database.user_database import UserDatabase
from typing import List, Optional


class UserRepository:

    def __init__(self, db: Session):
        self.db_layer = UserDatabase(db)

    def create_user(self, email: str, hashed_password: str) -> UserResponse:
        """Create a new user"""
        database_response = self.db_layer.create_user(email, hashed_password)
        return UserResponse.model_validate(database_response)

    def get_user_by_email(self, email: str) -> Optional[UserEntity]:
        database_response = self.db_layer.get_user_by_email(email)
        return database_response

    def get_user_by_id(self, user_id: int) -> Optional[UserResponse]:
        """Get user by ID - returns None if not found"""
        database_response = self.db_layer.get_user_by_id(user_id)
        if not database_response:
            return None
        return UserResponse.model_validate(database_response)
