from fastapi import APIRouter, Depends, HTTPException, Form, UploadFile, File
from sqlalchemy.orm import Session

from application.activity_service import ActivityService
from application.models.activites import ActivityResponse
from application.models.career_interest import CareerInterestResponse
from application.models.skill import SkillResponse
from database.database import get_db
from application.profile_service import ProfileService
from application.user_service import UserService
from application.models.profile import ProfileCreate, ProfileResponse, ProfileUpdate
from typing import List, Optional, Union

from persistence.activity_repository import ActivityRepository
from persistence.career_interest_repository import CareerInterestRepository
from persistence.profile_repository import ProfileRepository
from persistence.skill_repository import SkillRepository
from persistence.user_repository import UserRepository
from util.auth_dependencies import get_current_user
from util.file_utils import save_upload_file

router = APIRouter()


@router.post("/create", response_model=ProfileResponse)
def create_profile(
    program_of_study: str = Form(...),
    career_interest_id: int = Form(...),
    work_experiences: Optional[str] = Form(None),
    certification: Optional[str] = Form(None),
    soft_skills: List[str] = Form(...),
    technical_skill_ids: List[int] = Form(...),
    campus_activity_ids: Optional[List[int]] = Form(None),
    avatar: Union[UploadFile, str, None] = File(None, exclude_if_none=True),
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user),
):
    user_id = user["user_id"]
    # check user id validation
    try:
        user_service = UserService(UserRepository(db))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    try:
        user = user_service.get_user_by_id(user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail="User not found")
    if not avatar:
        avatar_path = "uploads/default.jpg"
    else:
        # save the avatar file
        avatar_path = save_upload_file(avatar, filename_prefix=str(user_id))

    # save soft_skills

    # create profile instance
    profile_create = ProfileCreate(
        program_of_study=program_of_study,
        career_interest_id=career_interest_id,
        work_experiences=work_experiences,
        certification=certification,
        soft_skills=soft_skills,
        technical_skill_ids=technical_skill_ids,
        campus_activity_ids=campus_activity_ids,
        avatar_path=avatar_path,
    )
    profile_service = ProfileService(
        ProfileRepository(db), SkillRepository(db), ActivityRepository(db), CareerInterestRepository(db)
    )
    try:
        return profile_service.create_profile(user_id, profile_create)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/view", response_model=ProfileResponse)
def view_profile(db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    user_id = user["user_id"]
    """Get the profile of a user by user id"""
    # check user id validation
    user_service = UserService(UserRepository(db))
    try:
        user = user_service.get_user_by_id(user_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="User not found")

    # get profile by user id
    profile_service = ProfileService(
        ProfileRepository(db), SkillRepository(db), ActivityRepository(db), CareerInterestRepository(db)
    )
    try:
        profile = profile_service.get_profile_by_user_id(user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return profile


@router.put("/edit", response_model=ProfileResponse)
def update_profile(
    program_of_study: str = Form(...),
    career_interest_id: int = Form(...),
    work_experiences: Optional[str] = Form(None),
    certification: Optional[str] = Form(None),
    soft_skills: List[str] = Form(...),
    technical_skill_ids: List[int] = Form(...),
    campus_activity_ids: Optional[List[int]] = Form(None),
    avatar: Union[UploadFile, str, None] = File(None, exclude_if_none=True),
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user),
):
    """Update profile info"""
    user_id = user["user_id"]
    # check user id validation
    user_service = UserService(UserRepository(db))
    try:
        user = user_service.get_user_by_id(user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    # check whether the user have a profile
    profile_service = ProfileService(
        ProfileRepository(db), SkillRepository(db), ActivityRepository(db), CareerInterestRepository(db)
    )
    try:
        profile = profile_service.get_profile_by_user_id(user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    # whether the avatar is updated
    if avatar:
        avatar_path = save_upload_file(avatar, filename_prefix=str(user_id))
    else:
        avatar_path = profile.avatar_path
    # create profile instance
    profile_create = ProfileUpdate(
        id=profile.id,
        program_of_study=program_of_study,
        career_interest_id=career_interest_id,
        work_experiences=work_experiences,
        certification=certification,
        soft_skills=soft_skills,
        technical_skill_ids=technical_skill_ids,
        campus_activity_ids=campus_activity_ids,
        avatar_path=avatar_path,
    )
    return profile_service.update_profile(profile_create)


@router.get("/{career_interest_id}/technical_skills", response_model=List[SkillResponse])
def get_technical_skills_by_career_interest_id(career_interest_id: int, db: Session = Depends(get_db)):
    """Get technical skills by career interest id"""
    profile_service = ProfileService(
        ProfileRepository(db), SkillRepository(db), ActivityRepository(db), CareerInterestRepository(db)
    )
    return profile_service.get_technical_skills_by_career_interest_id(career_interest_id)


@router.get("/career_interest", response_model=List[CareerInterestResponse])
def get_all_career_interests(db: Session = Depends(get_db)):
    """Get all career interests"""
    profile_service = ProfileService(
        ProfileRepository(db), SkillRepository(db), ActivityRepository(db), CareerInterestRepository(db)
    )
    return profile_service.get_all_career_interests()


@router.get("/skill_gaps", response_model=List[SkillResponse])
def get_skill_gaps_by_user_id(db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    user_id = user["user_id"]
    """Get all skills gaps"""
    profile_service = ProfileService(
        ProfileRepository(db), SkillRepository(db), ActivityRepository(db), CareerInterestRepository(db)
    )
    return profile_service.get_skill_gaps_by_user_id(user_id)


@router.get("/activity", response_model=List[ActivityResponse])
def get_all_activities(db: Session = Depends(get_db)) -> List[ActivityResponse]:
    """Get all activity data from the database"""
    activity_repository = ActivityRepository(db)
    service = ActivityService(activity_repository)
    activities = service.get_all_activities()
    return activities
