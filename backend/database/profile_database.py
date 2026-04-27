from typing import Optional, List

from sqlalchemy.orm import Session

from database.entities.career_interest import CareerInterestEntity
from database.entities.profile import ProfileEntity
from database.entities.skill import SkillEntity


class ProfileDatabase:
    def __init__(self, db: Session):
        self.db = db

    def create_profile(self, profile: ProfileEntity) -> ProfileEntity:
        """Create a new profile"""
        try:
            self.db.add(profile)
            self.db.commit()
            self.db.refresh(profile)
            return profile
        except Exception as e:
            self.db.rollback()
            raise e

    def get_profile_by_user_id(self, user_id: int) -> Optional[ProfileEntity]:
        """Get profile by user id"""
        return self.db.query(ProfileEntity).filter(ProfileEntity.user_id == user_id).first()

    def get_profile_by_id(self, profile_id: int) -> Optional[ProfileEntity]:
        """Get profile by id"""
        return self.db.query(ProfileEntity).filter(ProfileEntity.id == profile_id).first()

    def update_profile(self, profile: ProfileEntity) -> ProfileEntity:
        """Update profile"""
        try:
            self.db.commit()
            self.db.refresh(profile)
            return profile
        except Exception as e:
            self.db.rollback()
            raise e

    def get_technical_skills_by_career_interest_id(self, career_interest_id: int) -> List[SkillEntity]:
        """Get technical skills by career interest id"""
        return (
            self.db.query(SkillEntity)
            .filter(SkillEntity.career_interest.any(CareerInterestEntity.id == career_interest_id))
            .all()
        )
