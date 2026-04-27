from fastapi import APIRouter, Request, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database.database import get_db
from application.activity_service import ActivityService
from application.models.activites import ActivityResponse
from application.profile_service import ProfileService
from persistence.profile_repository import ProfileRepository
from persistence.skill_repository import SkillRepository
from persistence.activity_repository import ActivityRepository
from persistence.career_interest_repository import CareerInterestRepository
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate

from util.auth_dependencies import get_current_user

router = APIRouter()


@router.get("/activity", response_model=Page[ActivityResponse])
def get_all_activities(db: Session = Depends(get_db)) -> List[ActivityResponse]:
    """Get all activity data from the database"""
    activity_repository = ActivityRepository(db)
    service = ActivityService(activity_repository)
    query = service.get_all_activities()

    return paginate(query)


@router.get("/recommendActivity", response_model=List[ActivityResponse])
def get_recommendations(
    request: Request, db: Session = Depends(get_db), user: dict = Depends(get_current_user)
) -> List[ActivityResponse]:
    user_id = user["user_id"]
    """Get recommended activities based on a specific user"""
    profile_service = ProfileService(
        ProfileRepository(db), SkillRepository(db), ActivityRepository(db), CareerInterestRepository(db)
    )
    profile = profile_service.get_profile_by_user_id(user_id)

    career_interest_repository = CareerInterestRepository(db)
    career_interest = career_interest_repository.get_career_interest_by_id(profile.career_interest_id)
    user_details = {
        "program_of_study": profile.program_of_study,
        "career_interest": career_interest,
        "previous_experiences": profile.work_experiences,
        "certification": profile.certification,
        "skills": ", ".join([s.name for s in profile.technical_skill]),
    }

    vector_data = request.app.extra["activity_vector_data"]

    activity_repository = ActivityRepository(db)
    service = ActivityService(activity_repository)
    recommendations = service.get_recommendations(
        user_id, user_details, vector_data["vectors"], vector_data["vectorizer"]
    )

    return recommendations


@router.get("/first_recommend_activity", response_model=ActivityResponse)
def get_the_first_activity_recommendation(
    request: Request, db: Session = Depends(get_db), user: dict = Depends(get_current_user)
) -> ActivityResponse:
    """Get the first activity recommendation"""
    recommendations = get_recommendations(request, db, user)
    try:
        return recommendations[0]
    except IndexError:
        raise HTTPException(status_code=404, detail="No activity recommendation found")
