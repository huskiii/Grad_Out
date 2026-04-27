from sqlalchemy.orm import Session, Query
from typing import List
from database.activity_database import ActivityDatabase
from application.models.activites import ActivityResponse
from database.entities.activity import ActivityEntity


class ActivityRepository:
    def __init__(self, db: Session):
        self.db_layer = ActivityDatabase(db)

    def get_all_activities(self) -> Query:
        """Retrieve all activities records from the database"""
        return self.db_layer.get_all_activities()

    def get_recommended_activities(self, user_id: int, ids: List[int]) -> List[ActivityResponse]:
        """Retrieve activities matching a specific list of IDs"""
        database_response = self.db_layer.get_recommended_activities(user_id, ids)

        return [ActivityResponse.model_validate(obj) for obj in database_response]

    def get_activities_by_ids(self, ids: List[int]) -> List[ActivityEntity]:
        """Retrieve activities matching a specific list of IDs"""
        database_response = self.db_layer.get_activities_by_ids(ids)

        return database_response
