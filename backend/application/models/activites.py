from pydantic import BaseModel, ConfigDict


class ActivityResponse(BaseModel):
    id: int
    title: str
    description: str
    url: str
    type: str

    # Allows us to create Pydantic models directly from ORM objects
    model_config = ConfigDict(from_attributes=True)
