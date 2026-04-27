from fastapi import APIRouter, Request, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database.database import get_db
from application.course_service import CourseService
from application.models.course import CourseResponse
from persistence.course_repository import CourseRepository
from application.profile_service import ProfileService
from persistence.profile_repository import ProfileRepository
from persistence.skill_repository import SkillRepository
from persistence.activity_repository import ActivityRepository
from persistence.career_interest_repository import CareerInterestRepository
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate

from util.auth_dependencies import get_current_user

router = APIRouter()


@router.get("/course", response_model=Page[CourseResponse])
def get_courses(
    search: Optional[str] = Query(None, description="Search name, testimonial, or career"),
    db: Session = Depends(get_db),
):
    """Get all courses from the database"""
    course_repository = CourseRepository(db)
    service = CourseService(course_repository)
    query = service.get_all_courses(search=search)
    return paginate(query)


@router.get("/recommendCourse", response_model=Page[CourseResponse])
def get_recommendations(
    request: Request,
    search: Optional[str] = Query(None, description="Search name, testimonial, or career"),
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user),
) -> List[CourseResponse]:
    user_id = user["user_id"]
    """Get recommended courses based on a specific user"""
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

    vector_data = request.app.extra["course_vector_data"]

    course_repository = CourseRepository(db)
    service = CourseService(course_repository)
    recommendations = service.get_recommendations(
        user_details, vector_data["vectors"], vector_data["vectorizer"], search=search
    )

    return paginate(recommendations)


@router.get("/searchCourse", response_model=List[CourseResponse])
def get_all_courses(user_query: str, request: Request, db: Session = Depends(get_db)) -> List[CourseResponse]:
    """Get all course data from the database"""
    vector_data = request.app.extra["course_vector_data"]

    course_repository = CourseRepository(db)
    service = CourseService(course_repository)
    search_results = service.get_recommendations(user_query, vector_data["vectors"], vector_data["vectorizer"])

    return search_results
