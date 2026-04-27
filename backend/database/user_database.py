from sqlalchemy.orm import Session
from typing import Optional

from database.entities.user import UserEntity


# Database operations layer
class UserDatabase:
    def __init__(self, db: Session):
        self.db = db

    def create_user(self, email: str, password: str) -> UserEntity:
        """Create a new user in the database"""
        try:
            user = UserEntity(email=email, password=password)
            self.db.add(user)
            self.db.commit()
            self.db.refresh(user)
            return user
        except Exception as e:
            self.db.rollback()
            raise e

    def get_user_by_email(self, email: str) -> Optional[UserEntity]:
        """Retrieve a specific user by email"""
        return self.db.query(UserEntity).filter(UserEntity.email == email).first()

    def get_user_by_id(self, user_id: int) -> Optional[UserEntity]:
        """Retrieve a specific user by ID"""
        return self.db.query(UserEntity).filter(UserEntity.id == user_id).first()
