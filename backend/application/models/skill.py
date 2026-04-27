from typing import List, Optional

from pydantic import BaseModel, ConfigDict


class Skill(BaseModel):
    name: str


class SkillResponse(Skill):
    id: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)
