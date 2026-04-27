from sqlalchemy import or_, func
from sqlalchemy.orm import Session, Query
from typing import List, Optional

from database.entities.course import CourseEntity


# Database operations layer
class CourseDatabase:
    def __init__(self, db: Session):
        self.db = db

    def get_all_courses(self, search: Optional[str] = None) -> Query:
        """Return a query object for all courses"""
        # return self.db.query(CourseEntity)
        query = self.db.query(CourseEntity)

        # filter by search on name, testimonial, or career
        if search:
            like_search = f"%{search}%"
            query = query.filter(
                or_(
                    CourseEntity.code.ilike(like_search),
                    CourseEntity.name.ilike(like_search),
                    CourseEntity.faculty.ilike(like_search),
                    CourseEntity.level.ilike(like_search),
                    CourseEntity.delivery.ilike(like_search),
                    CourseEntity.terms.ilike(like_search),
                    CourseEntity.delivery.ilike(like_search),
                )
            )

        return query

    def get_recommended_courses(self, ids: List[int], search: Optional[str] = None) -> Query:
        """Retrieve courses whose IDs are in the provided list."""
        # return self.db.query(CourseEntity).filter(CourseEntity.id.in_(ids)).all()
        query = self.db.query(CourseEntity).filter(CourseEntity.id.in_(ids))

        if search:
            like_search = f"%{search.lower()}%"
            query = query.filter(
                or_(
                    CourseEntity.code.ilike(like_search),
                    CourseEntity.name.ilike(like_search),
                    CourseEntity.faculty.ilike(like_search),
                    CourseEntity.level.ilike(like_search),
                    CourseEntity.delivery.ilike(like_search),
                    CourseEntity.terms.ilike(like_search),
                    CourseEntity.delivery.ilike(like_search),
                )
            )

        return query

    def get_courses_by_ids(self, ids: List[int]) -> List[CourseEntity]:
        """Retrieve courses whose IDs are in the provided list."""
        return self.db.query(CourseEntity).filter(CourseEntity.id.in_(ids)).all()
