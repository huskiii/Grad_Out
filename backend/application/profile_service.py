from typing import List

from application.models.activites import ActivityResponse
from application.models.career_interest import CareerInterestResponse
from application.models.profile import ProfileResponse, ProfileCreate, ProfileUpdate
from application.models.skill import SkillResponse
from database.entities.profile import ProfileEntity
from persistence.activity_repository import ActivityRepository
from persistence.profile_repository import ProfileRepository
from persistence.skill_repository import SkillRepository
from persistence.career_interest_repository import CareerInterestRepository


class ProfileService:
    def __init__(
        self,
        profile_repository: ProfileRepository,
        skill_repository: SkillRepository,
        activity_repository: ActivityRepository,
        career_interest_repository: CareerInterestRepository,
    ):
        self.profile_repository = profile_repository
        self.skill_repository = skill_repository
        self.activity_repository = activity_repository
        self.career_interest_repository = career_interest_repository

    def create_profile(self, user_id: int, profile: ProfileCreate) -> ProfileResponse:
        """Create a new profile"""
        # check the existence of profile
        if self.profile_repository.get_profile_by_user_id(user_id):
            raise ValueError("Profile already exists")
        # get technical_skills by ids
        technical_skills = self.skill_repository.get_skills_by_ids(profile.technical_skill_ids)
        # get campus_activities by ids
        campus_activities = self.activity_repository.get_activities_by_ids(profile.campus_activity_ids)
        # get career_interest by id
        try:
            career_interest = self.career_interest_repository.get_career_interest_by_id(profile.career_interest_id)
        except ValueError:
            raise ValueError("Career interest not exists")

        # create profile entity
        profile_entity = ProfileEntity(
            program_of_study=profile.program_of_study,
            work_experiences=profile.work_experiences,
            certification=profile.certification,
            avatar_path=profile.avatar_path,
            user_id=user_id,
            career_interest_id=profile.career_interest_id,
        )
        profile_entity.soft_skills_list = profile.soft_skills
        profile_entity.technical_skills = technical_skills
        profile_entity.campus_activities = campus_activities

        new_profile = self.profile_repository.create_profile(profile_entity)
        return entity_to_response(new_profile)

    def get_profile_by_user_id(self, user_id: int) -> ProfileResponse:
        """Get profile by user id"""
        profile = self.profile_repository.get_profile_by_user_id(user_id)
        if profile is None:
            raise ValueError("Profile not found")
        return entity_to_response(profile)

    def update_profile(self, profile: ProfileUpdate) -> ProfileResponse:
        """Update profile"""
        # get the original profile info
        original_profile_entity = self.profile_repository.get_profile_by_id(profile.id)

        # get new skill entities
        new_technical_skill_entities = self.skill_repository.get_skills_by_ids(profile.technical_skill_ids)
        new_campus_activity_entities = self.activity_repository.get_activities_by_ids(profile.campus_activity_ids)

        try:
            career_interest = self.career_interest_repository.get_career_interest_by_id(profile.career_interest_id)
        except ValueError:
            raise ValueError("Career interest not exists")

        # update profile info
        original_profile_entity.soft_skills_list = profile.soft_skills
        original_profile_entity.program_of_study = profile.program_of_study
        original_profile_entity.career_interest_id = profile.career_interest_id
        original_profile_entity.work_experiences = profile.work_experiences
        original_profile_entity.certification = profile.certification
        original_profile_entity.avatar_path = profile.avatar_path
        original_profile_entity.technical_skills = new_technical_skill_entities
        original_profile_entity.campus_activities = new_campus_activity_entities

        updated_entity = self.profile_repository.update_profile(original_profile_entity)
        return entity_to_response(updated_entity)

    def get_technical_skills_by_career_interest_id(self, career_interest_id: int) -> List[SkillResponse]:
        """Get technical skills by career interest"""
        technical_skills = self.profile_repository.get_technical_skills_by_career_interest_id(career_interest_id)
        return [SkillResponse.model_validate(s) for s in technical_skills]

    def get_all_career_interests(self) -> List[CareerInterestResponse]:
        """Get career interest"""
        career_interests = self.career_interest_repository.get_all_career_interests()
        return [CareerInterestResponse.model_validate(s) for s in career_interests]

    def get_skill_gaps_by_user_id(self, user_id: int) -> List[SkillResponse]:
        """Get skill gaps"""
        profile = self.profile_repository.get_profile_by_user_id(user_id)
        career_interest_id = profile.career_interest_id
        all_technical_skills = self.profile_repository.get_technical_skills_by_career_interest_id(career_interest_id)
        user_skill_ids = [skill.id for skill in profile.technical_skills]
        skill_gaps = [skill for skill in all_technical_skills if skill.id not in user_skill_ids]
        return [SkillResponse.model_validate(skill_gap) for skill_gap in skill_gaps]


# helper function for entity to response
def entity_to_response(profile_entity: ProfileEntity) -> ProfileResponse:
    certification = profile_entity.certification or ""
    work_experiences = profile_entity.work_experiences or ""
    # soft_skills to list SkillResponse
    soft_skills_resp = [SkillResponse(name=skill_name) for skill_name in profile_entity.soft_skills_list]

    # parse technical_skills entity to SkillResponse
    technical_skills_resp = [SkillResponse.model_validate(skill) for skill in profile_entity.technical_skills]

    # parse campus_activities entity to ActivityResponse
    campus_activities_resp = [ActivityResponse.model_validate(act) for act in profile_entity.campus_activities]

    return ProfileResponse(
        id=profile_entity.id,
        program_of_study=profile_entity.program_of_study,
        career_interest_id=profile_entity.career_interest_id,
        work_experiences=work_experiences,
        certification=certification,
        avatar_path=profile_entity.avatar_path,
        user_id=profile_entity.user_id,
        soft_skills=soft_skills_resp,
        technical_skill=technical_skills_resp,
        campus_activity=campus_activities_resp,
    )
