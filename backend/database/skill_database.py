from typing import List, Optional

from sqlalchemy.orm import Session

from database.entities.profile import ProfileEntity
from database.entities.skill import SkillEntity


class SkillDatabase:
    def __init__(self, db: Session):
        self.db = db

    def get_skill_by_id(self, id: int) -> Optional[SkillEntity]:
        """Get a skill by its id."""
        skill = self.db.query(SkillEntity).filter(SkillEntity.id == id).first()
        return skill

    def get_skills_by_ids(self, ids: List[int]) -> List[SkillEntity]:
        """Get a list of skills by names."""
        skills = self.db.query(SkillEntity).filter(SkillEntity.id.in_(ids)).all()
        return skills

    def get_all_skills(self) -> List[SkillEntity]:
        """Retrieve all skills"""
        return self.db.query(SkillEntity).all()

    def get_skills_by_profile_id(self, profile_id: int) -> List[SkillEntity]:
        """Get a list of skills by profile_id."""
        return self.db.query(SkillEntity).filter(SkillEntity.profiles.any(ProfileEntity.id == profile_id)).all()

    def get_skills_by_alumni(self) -> List[SkillEntity]:
        """Get a list of alumni skills."""
        return self.db.query(SkillEntity).filter(SkillEntity.alumni.any()).all()
