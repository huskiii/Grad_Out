from pydantic import BaseModel, ConfigDict


class CareerInterest(BaseModel):
    name: str


class CareerInterestResponse(CareerInterest):
    id: int

    model_config = ConfigDict(from_attributes=True)
