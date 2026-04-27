from sqlalchemy.orm import Session, Query
from typing import List, Optional
from database.course_database import CourseDatabase
from application.models.course import CourseResponse


class CourseRepository:
    def __init__(self, db: Session):
        self.db_layer = CourseDatabase(db)

    def get_all_courses(self, search: Optional[str] = None) -> Query:
        """Return SQLAlchemy query for courses"""
        return self.db_layer.get_all_courses(search)

    def get_recommended_courses(self, ids: List[int], search: Optional[str] = None) -> Query:
        """Retrieve courses matching a specific list of IDs"""
        database_response = self.db_layer.get_recommended_courses(ids, search)
        return database_response

    def get_courses_by_ids(self, ids: List[int]) -> List[CourseResponse]:
        """Retrieve courses matching a specific list of IDs"""
        database_response = self.db_layer.get_courses_by_ids(ids)

        return [CourseResponse.model_validate(obj) for obj in database_response]
