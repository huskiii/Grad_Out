from typing import List

from sqlalchemy.orm import Session
from application.models.skill import SkillResponse
from database.entities.skill import SkillEntity
from database.skill_database import SkillDatabase


class SkillRepository:
    def __init__(self, db: Session):
        self.db_layer = SkillDatabase(db)

    def get_skill_by_id(self, id: int) -> SkillResponse:
        skill = self.db_layer.get_skill_by_id(id)
        return SkillResponse.model_validate(skill)

    def get_skills_by_ids(self, ids: List[int]) -> List[SkillEntity]:
        skills = self.db_layer.get_skills_by_ids(ids)
        return skills

    def get_all_skills(self) -> List[SkillResponse]:
        skills = self.db_layer.get_all_skills()
        return [SkillResponse.model_validate(s) for s in skills]

    def get_skills_by_profile_id(self, profile_id: int) -> List[SkillEntity]:
        skills = self.db_layer.get_skills_by_profile_id(profile_id)
        return skills

    def get_skills_by_alumni(self) -> List[SkillEntity]:
        skills = self.db_layer.get_skills_by_alumni()
        return skills
