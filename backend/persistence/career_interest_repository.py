from sqlalchemy.orm import Session
from typing import List

from database.career_interest_database import CareerInterestDatabase
from database.entities.career_interest import CareerInterestEntity


class CareerInterestRepository:
    def __init__(self, db: Session):
        self.db_layer = CareerInterestDatabase(db)

    def get_all_career_interests(self) -> List[CareerInterestEntity]:
        return self.db_layer.get_all_career_interests()

    def get_career_interest_by_id(self, id: int) -> CareerInterestEntity:
        database_response = self.db_layer.get_career_interest_by_id(id)
        return database_response
