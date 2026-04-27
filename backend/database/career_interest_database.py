from sqlalchemy.orm import Session
from typing import List, Optional

from database.entities.career_interest import CareerInterestEntity


# Database operations layer
class CareerInterestDatabase:
    def __init__(self, db: Session):
        self.db = db

    def get_all_career_interests(self) -> List[CareerInterestEntity]:
        return self.db.query(CareerInterestEntity).all()

    def get_career_interest_by_id(self, id: int) -> Optional[CareerInterestEntity]:
        return self.db.query(CareerInterestEntity).filter(CareerInterestEntity.id == id).first()
