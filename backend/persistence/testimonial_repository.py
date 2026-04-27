from sqlalchemy.orm import Session, Query
from typing import List, Optional
from database.testimonial_database import TestimonialDatabase
from application.models.testimonials import TestimonialResponse


class TestimonialRepository:
    def __init__(self, db: Session):
        self.db_layer = TestimonialDatabase(db)

    def get_all_testimonials(
        self, skill: Optional[str] = None, degree: Optional[str] = None, search: Optional[str] = None
    ) -> List[TestimonialResponse]:
        """Retrieve all testimonials and apply optional skill, degree or search filter."""
        database_response = self.db_layer.get_all_testimonials(skill, degree, search)

        return [TestimonialResponse.model_validate(obj) for obj in database_response]

    def get_recommended_testimonials(
        self, ids: List[int], skill: Optional[str] = None, degree: Optional[str] = None, search: Optional[str] = None
    ) -> List[TestimonialResponse]:
        """Retrieve testimonials whose IDs are in the provided list and apply optional skill, degree or search filter."""
        database_response = self.db_layer.get_recommended_testimonials(ids, skill, degree, search)

        return [TestimonialResponse.model_validate(obj) for obj in database_response]

    def get_degree_by_alumni(self) -> List[str]:
        degrees = self.db_layer.get_degree_by_alumni()
        return degrees
