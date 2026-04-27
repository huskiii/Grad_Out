from typing import Dict, List, Optional
from sklearn.feature_extraction.text import TfidfVectorizer
from application.models.course import CourseResponse
from persistence.course_repository import CourseRepository
from recommender.recommender import recommend_by_text
from sqlalchemy.orm import Query


class CourseService:
    """Service layer that contains business logic and coordinates repository operations"""

    def __init__(self, course_repository: CourseRepository):
        self.course_repository = course_repository

    def get_all_courses(self, search: Optional[str] = None) -> Query:
        return self.course_repository.get_all_courses(search)

    def get_recommended_courses(self, top_courses: Dict, search: Optional[str]) -> Query:
        """Given top courses IDs with scores, fetch full data from DB"""
        ids = [int(rec["id"]) for rec in top_courses]
        recommended_courses = self.course_repository.get_recommended_courses(ids, search)

        return recommended_courses

    def get_recommendations(
        self, user_input: str, id_vector_map: Dict, vectorizer: TfidfVectorizer, search: Optional[str] = None
    ) -> Query:
        """Returns top k similar courses given a user profile"""
        top_courses = recommend_by_text(user_input, id_vector_map, vectorizer, top_k=20)
        top_courses_data = self.get_recommended_courses(top_courses, search)

        return top_courses_data

    def get_courses_by_ids(self, ids: List[int]) -> List[CourseResponse]:
        """Get courses by titles"""
        courses = self.course_repository.get_courses_by_ids(ids)
        return courses
