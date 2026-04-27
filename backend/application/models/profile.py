from pydantic import BaseModel, ConfigDict
from typing import List, Optional

from application.models.activites import ActivityResponse
from application.models.skill import SkillResponse


class ProfileCreate(BaseModel):
    program_of_study: str
    career_interest_id: int
    work_experiences: Optional[str]
    certification: Optional[str]
    avatar_path: Optional[str]
    soft_skills: List[str]
    technical_skill_ids: List[int]
    campus_activity_ids: Optional[List[int]]


class ProfileResponse(BaseModel):
    id: int
    program_of_study: str
    career_interest_id: int
    work_experiences: str
    certification: str
    soft_skills: List[SkillResponse]
    technical_skill: List[SkillResponse]
    campus_activity: List[ActivityResponse]
    avatar_path: str
    user_id: int

    model_config = ConfigDict(from_attributes=True)


class ProfileUpdate(BaseModel):
    id: int
    program_of_study: str
    career_interest_id: int
    work_experiences: Optional[str]
    certification: Optional[str]
    soft_skills: List[str]
    technical_skill_ids: List[int]
    campus_activity_ids: Optional[List[int]]
    avatar_path: str
