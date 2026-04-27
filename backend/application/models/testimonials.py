from typing import List
from pydantic import BaseModel, ConfigDict
from fastapi_pagination import Page

from application.models.skill import SkillResponse


class TestimonialResponse(BaseModel):
    id: int
    name: str
    photo_path: str
    testimonial: str
    degree: str
    career: str
    skills: List[SkillResponse]
    # Allows us to create Pydantic models directly from ORM objects
    model_config = ConfigDict(from_attributes=True)


class RecommendedTestimonialResponse(BaseModel):
    id: int
    name: str
    photo_path: str
    testimonial: str
    degree: str
    career: str
    score: str
    skills: List[SkillResponse]

    # Allows us to create Pydantic models directly from ORM objects
    model_config = ConfigDict(from_attributes=True)


PaginatedTestimonials = Page[TestimonialResponse]
