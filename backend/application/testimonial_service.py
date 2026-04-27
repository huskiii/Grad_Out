from typing import Dict, List, Optional
from sklearn.feature_extraction.text import TfidfVectorizer

from persistence.skill_repository import SkillRepository
from persistence.testimonial_repository import TestimonialRepository
from application.models.testimonials import TestimonialResponse, RecommendedTestimonialResponse
from recommender.recommender import recommend_by_text


class TestimonialService:
    """Service layer that contains business logic and coordinates repository operations"""

    def __init__(self, testimonial_repository: TestimonialRepository, skill_repository: SkillRepository):
        self.testimonial_repository = testimonial_repository
        self.skill_repository = skill_repository

    def get_all_testimonials(
        self, skill: Optional[str] = None, degree: Optional[str] = None, search: Optional[str] = None
    ) -> List[TestimonialResponse]:
        """Retrieve all testimonials and apply optional skill, degree or search filter."""
        return self.testimonial_repository.get_all_testimonials(skill, degree, search)

    def get_recommended_testimonials(
        self,
        top_testimonials: Dict,
        skill: Optional[str] = None,
        degree: Optional[str] = None,
        search: Optional[str] = None,
    ) -> List[TestimonialResponse]:
        """Given top testimonial IDs with scores, fetch full data from DB"""
        ids = [int(rec["id"]) for rec in top_testimonials]
        recommended_testimonials = self.testimonial_repository.get_recommended_testimonials(ids, skill, degree, search)

        return recommended_testimonials

    def categorise_score(self, score: float) -> str:
        if score >= 0.5:
            return "high"
        elif score >= 0.2:
            return "good"
        elif score > 0:
            return "moderate"

    def get_recommendations(
        self,
        user_input: str,
        id_vector_map: Dict,
        vectorizer: TfidfVectorizer,
        skill: Optional[str] = None,
        degree: Optional[str] = None,
        search: Optional[str] = None,
    ) -> List[RecommendedTestimonialResponse]:
        """Returns top k similar testimonials given a user profile"""
        top_testimonials = recommend_by_text(user_input, id_vector_map, vectorizer, top_k=20)
        top_testimonials_data = self.get_recommended_testimonials(top_testimonials, skill, degree, search)

        # Attach scores
        score_map = {int(item["id"]): item["score"] for item in top_testimonials}

        top_testimonials_data.sort(key=lambda t: score_map.get(int(t.id), 0.0), reverse=True)

        # Build new response list with scores
        recommended_responses = [
            RecommendedTestimonialResponse(
                id=testimonial.id,
                name=testimonial.name,
                photo_path=testimonial.photo_path,
                testimonial=testimonial.testimonial,
                degree=testimonial.degree,
                career=testimonial.career,
                score=self.categorise_score(score_map.get(testimonial.id, 0.0)),
                skills=testimonial.skills,
            )
            for testimonial in top_testimonials_data
        ]

        return recommended_responses

    def get_degree_by_alumni(self) -> List[str]:
        degrees = self.testimonial_repository.get_degree_by_alumni()
        return degrees
