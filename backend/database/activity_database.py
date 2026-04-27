from sqlalchemy.orm import Session, Query
from sqlalchemy import select
from typing import List, Optional

from database.entities.activity import ActivityEntity
from database.entities.association import profile_activity


# Database operations layer
class ActivityDatabase:
    def __init__(self, db: Session):
        self.db = db

    def get_all_activities(self) -> Query:
        """Retrieve all activities in the database"""
        return self.db.query(ActivityEntity)

    def get_recommended_activities(self, user_id: int, ids: List[int]) -> List[ActivityEntity]:
        """Retrieve activities whose IDs are in the provided list."""
        subquery = (
            self.db.query(profile_activity.c.activity_id).filter(profile_activity.c.profile_id == user_id).subquery()
        )

        # dont include those activities in the subquery i.e. activities that the user has already participated in
        result = (
            self.db.query(ActivityEntity)
            .filter(ActivityEntity.id.in_(ids))
            .filter(~ActivityEntity.id.in_(select(subquery)))
            .all()
        )

        return result

    def get_activities_by_ids(self, ids: List[int]) -> List[ActivityEntity]:
        """Retrieve activities whose IDs are in the provided list."""
        return self.db.query(ActivityEntity).filter(ActivityEntity.id.in_(ids)).all()
