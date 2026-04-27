from fastapi import APIRouter, Request, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from application.models.skill import SkillResponse
from database.database import get_db
from application.testimonial_service import TestimonialService
from application.models.testimonials import TestimonialResponse, RecommendedTestimonialResponse
from persistence.testimonial_repository import TestimonialRepository
from application.profile_service import ProfileService
from persistence.profile_repository import ProfileRepository
from persistence.skill_repository import SkillRepository
from persistence.activity_repository import ActivityRepository
from persistence.career_interest_repository import CareerInterestRepository
from fastapi_pagination import Page, paginate
from fastapi_pagination.utils import disable_installed_extensions_check

from util.auth_dependencies import get_current_user

disable_installed_extensions_check()

router = APIRouter()


@router.get("/testimonials", response_model=Page[TestimonialResponse])
def get_all_testimonials(
    skill: Optional[str] = Query(None, description="Filter by skill"),
    degree: Optional[str] = Query(None, description="Filter by degree"),
    search: Optional[str] = Query(None, description="Search name, testimonial, or career"),
    db: Session = Depends(get_db),
):
    """Retrieve all testimonials and apply optional skill, degree or search filter."""
    testimonial_repository = TestimonialRepository(db)
    service = TestimonialService(testimonial_repository, SkillRepository(db))
    testimonials = service.get_all_testimonials(skill=skill, degree=degree, search=search)

    return paginate(testimonials)


def fetch_recommendations(
    user_id: int,
    request: Request,
    db: Session,
    skill: Optional[str] = None,
    degree: Optional[str] = None,
    search: Optional[str] = None,
) -> List[RecommendedTestimonialResponse]:
    profile_service = ProfileService(
        ProfileRepository(db), SkillRepository(db), ActivityRepository(db), CareerInterestRepository(db)
    )
    profile = profile_service.get_profile_by_user_id(user_id)

    career_interest_service = CareerInterestRepository(db)
    career_interest = career_interest_service.get_career_interest_by_id(profile.career_interest_id)
    user_details = {
        "program_of_study": profile.program_of_study,
        "career_interest": career_interest,
        "previous_experiences": profile.work_experiences,
        "certification": profile.certification,
        "skills": ", ".join([s.name for s in profile.technical_skill]),
    }

    vector_data = request.app.extra["vector_data"]
    testimonial_repository = TestimonialRepository(db)
    service = TestimonialService(testimonial_repository, SkillRepository(db))
    return service.get_recommendations(
        user_details, vector_data["vectors"], vector_data["vectorizer"], skill, degree, search
    )


@router.get("/recommendTestiomonial", response_model=Page[RecommendedTestimonialResponse])
def get_recommendations(
    request: Request,
    skill: Optional[str] = Query(None),
    degree: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user),
) -> List[RecommendedTestimonialResponse]:
    user_id = user["user_id"]
    recommendations = fetch_recommendations(user_id, request, db, skill, degree, search)

    return paginate(recommendations)


@router.get("/skills", response_model=List[SkillResponse])
def get_all_alumni_skills(db: Session = Depends(get_db)):
    """Get alumni skills from the database"""
    skill_repository = SkillRepository(db)
    skills = skill_repository.get_skills_by_alumni()
    return skills


@router.get("/recommend_alumni_skills", response_model=List[SkillResponse])
def get_recommend_alumni_skills(
    request: Request, db: Session = Depends(get_db), user: dict = Depends(get_current_user)
) -> List[SkillResponse]:
    """Get all skills from the database"""
    user_id = user["user_id"]
    recommended_testimonials = fetch_recommendations(user_id, request, db)

    skill_ids = set()
    unique_skills = []

    for testimonial in recommended_testimonials:
        for skill in testimonial.skills:
            if skill.id not in skill_ids:
                skill_ids.add(skill.id)
                unique_skills.append(skill)

    return unique_skills


@router.get("/degree", response_model=List[str])
def get_all_alumni_degrees(db: Session = Depends(get_db)):
    """Get alumni degrees from the database"""
    testimonial_repository = TestimonialRepository(db)
    service = TestimonialService(testimonial_repository, SkillRepository(db))
    degrees = service.get_degree_by_alumni()

    return degrees


@router.get("/recommend_alumni_degree", response_model=List[str])
def get_recommend_alumni_degrees(
    request: Request, db: Session = Depends(get_db), user: dict = Depends(get_current_user)
) -> List[str]:
    """Get all skills from the database"""
    user_id = user["user_id"]
    recommended_testimonials = fetch_recommendations(user_id, request, db)

    degrees = set()

    for testimonial in recommended_testimonials:
        degrees.add(testimonial.degree)

    return degrees


@router.get("/first_recommend_alumni", response_model=RecommendedTestimonialResponse)
def get_the_first_alumni_recommendation(
    request: Request, db: Session = Depends(get_db), user: dict = Depends(get_current_user)
) -> RecommendedTestimonialResponse:
    """Get the first alumni recommendation"""
    user_id = user["user_id"]
    recommendations = fetch_recommendations(user_id, request, db)
    try:
        return recommendations[0]
    except IndexError:
        raise HTTPException(status_code=404, detail="No alumni recommendation found")
