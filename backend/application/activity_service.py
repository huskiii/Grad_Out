from typing import Dict, List
from sklearn.feature_extraction.text import TfidfVectorizer
from persistence.activity_repository import ActivityRepository
from application.models.activites import ActivityResponse
from recommender.recommender import recommend_by_text
from sqlalchemy.orm import Query


class ActivityService:
    """Service layer that contains business logic and coordinates repository operations"""

    def __init__(self, activity_repository: ActivityRepository):
        self.activity_repository = activity_repository

    def get_all_activities(self) -> Query:
        """Get all activities from the database"""
        return self.activity_repository.get_all_activities()

    def get_recommended_activities(self, user_id: int, top_activities: Dict) -> List[ActivityResponse]:
        """Given top activities IDs with scores, fetch full data from DB"""
        ids = [int(rec["id"]) for rec in top_activities]
        recommended_activities = self.activity_repository.get_recommended_activities(user_id, ids)

        return recommended_activities

    def get_recommendations(
        self, user_id: int, user_input: str, id_vector_map: Dict, vectorizer: TfidfVectorizer
    ) -> List[ActivityResponse]:
        """Returns top k similar activities given a user profile"""
        top_activities = recommend_by_text(user_input, id_vector_map, vectorizer, top_k=20)
        top_activities_data = self.get_recommended_activities(user_id, top_activities)

        return top_activities_data

    def get_activities_by_ids(self, ids: List[int]) -> List[ActivityResponse]:
        """Get activities by titles"""
        activities = self.activity_repository.get_activities_by_ids(ids)
        return activities
