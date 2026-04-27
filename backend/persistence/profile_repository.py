from typing import List

from sqlalchemy.orm import Session

from database.entities.profile import ProfileEntity
from database.entities.skill import SkillEntity
from database.profile_database import ProfileDatabase


class ProfileRepository:
    def __init__(self, db: Session):
        self.db_layer = ProfileDatabase(db)

    def create_profile(self, profile: ProfileEntity) -> ProfileEntity:
        database_response = self.db_layer.create_profile(profile)
        return database_response

    def get_profile_by_user_id(self, user_id: int) -> ProfileEntity:
        database_response = self.db_layer.get_profile_by_user_id(user_id)
        return database_response

    def get_profile_by_id(self, profile_id: int) -> ProfileEntity:
        database_response = self.db_layer.get_profile_by_id(profile_id)
        return database_response

    def update_profile(self, profile: ProfileEntity) -> ProfileEntity:
        database_response = self.db_layer.update_profile(profile)
        return database_response

    def get_technical_skills_by_career_interest_id(self, career_interest_id: int) -> List[SkillEntity]:
        database_response = self.db_layer.get_technical_skills_by_career_interest_id(career_interest_id)
        return database_response
