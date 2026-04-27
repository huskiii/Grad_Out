from pydantic import BaseModel, ConfigDict
from typing import Optional


class CourseResponse(BaseModel):
    id: int
    code: str
    name: str
    uoc: int
    faculty: str
    level: str
    terms: Optional[str] = None
    delivery: str
    prerequisites: Optional[str] = None
    overview: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
