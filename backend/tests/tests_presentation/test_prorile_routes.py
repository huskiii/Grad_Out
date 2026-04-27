from io import BytesIO

import pytest
from unittest.mock import Mock, patch
from fastapi import HTTPException, UploadFile
from presentation.profile_routes import create_profile, update_profile, view_profile, ProfileResponse
from sqlalchemy.orm import Session


@pytest.fixture
def mock_db():
    return Mock(spec=Session)


@pytest.fixture
def mock_user():
    return {"user_id": 1}


@pytest.fixture
def common_args():
    return {
        "program_of_study": "Computer Science",
        "career_interest_id": 2,
        "work_experiences": "3 years at company",
        "certification": "Certified Tester",
        "soft_skills": ["communication", "teamwork"],
        "technical_skill_ids": [1, 2],
        "campus_activity_ids": [1],
    }


from application.models.skill import SkillResponse
from application.models.activites import ActivityResponse
from application.models.profile import ProfileResponse

valid_profile_response = ProfileResponse(
    id=1,
    program_of_study="Computer Science",
    career_interest_id=2,
    work_experiences="3 years at company",
    certification="Certified Tester",
    soft_skills=[SkillResponse(id=1, name="communication")],
    technical_skill=[SkillResponse(id=2, name="python")],
    campus_activity=[ActivityResponse(id=1, title="coding club", type="IT", description="Coding Club", url="url")],
    avatar_path="uploads/1_avatar.png",
    user_id=1,
)


@pytest.fixture
def avatar_file():
    mock_file = Mock(spec=UploadFile)
    mock_file.filename = "avatar.png"
    mock_file.file = BytesIO(b"fake image bytes")
    return mock_file


@patch("presentation.profile_routes.get_current_user")
@patch("presentation.profile_routes.get_db")
@patch("presentation.profile_routes.UserService")
@patch("presentation.profile_routes.save_upload_file")
@patch("presentation.profile_routes.ProfileService")
def test_create_profile_success_with_avatar(
    mock_profile_service_cls,
    mock_save_upload_file,
    mock_user_service_cls,
    mock_get_db,
    mock_get_current_user,
    mock_db,
    mock_user,
    common_args,
    avatar_file,
):
    mock_get_db.return_value = mock_db
    mock_get_current_user.return_value = mock_user

    mock_user_service = Mock()
    mock_user_service.get_user_by_id.return_value = mock_user
    mock_user_service_cls.return_value = mock_user_service

    mock_save_upload_file.return_value = "uploads/1_avatar.png"

    mock_profile_service = Mock()
    mock_profile_service.create_profile.return_value = valid_profile_response
    mock_profile_service_cls.return_value = mock_profile_service

    response = create_profile(avatar=avatar_file, db=mock_db, user=mock_user, **common_args)
    assert isinstance(response, ProfileResponse)
    mock_save_upload_file.assert_called_once_with(avatar_file, filename_prefix="1")
    mock_profile_service.create_profile.assert_called_once()


@patch("presentation.profile_routes.get_current_user")
@patch("presentation.profile_routes.get_db")
@patch("presentation.profile_routes.UserService")
@patch("presentation.profile_routes.ProfileService")
def test_create_profile_success_without_avatar(
    mock_profile_service_cls, mock_user_service_cls, mock_get_db, mock_get_current_user, mock_db, mock_user, common_args
):
    mock_get_db.return_value = mock_db
    mock_get_current_user.return_value = mock_user

    mock_user_service = Mock()
    mock_user_service.get_user_by_id.return_value = mock_user
    mock_user_service_cls.return_value = mock_user_service

    mock_profile_service = Mock()
    mock_profile_service.create_profile.return_value = valid_profile_response
    mock_profile_service_cls.return_value = mock_profile_service

    args = common_args.copy()
    args.pop("work_experiences", None)
    args.pop("certification", None)
    args.pop("campus_activity_ids", None)

    response = create_profile(
        avatar=None,
        db=mock_db,
        user=mock_user,
        work_experiences=None,
        certification=None,
        campus_activity_ids=None,
        **args,
    )

    assert isinstance(response, ProfileResponse)
    mock_profile_service.create_profile.assert_called_once()


@patch("presentation.profile_routes.get_current_user")
@patch("presentation.profile_routes.get_db")
@patch("presentation.profile_routes.UserService")
def test_create_profile_user_not_found(
    mock_user_service_cls, mock_get_db, mock_get_current_user, mock_db, mock_user, common_args
):
    mock_get_db.return_value = mock_db
    mock_get_current_user.return_value = mock_user

    mock_user_service = Mock()
    mock_user_service.get_user_by_id.side_effect = ValueError("User not found")
    mock_user_service_cls.return_value = mock_user_service

    with pytest.raises(HTTPException) as exc_info:
        create_profile(avatar=None, db=mock_db, user=mock_user, **common_args)
    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == "User not found"


@patch("presentation.profile_routes.get_current_user")
@patch("presentation.profile_routes.get_db")
@patch("presentation.profile_routes.UserService")
@patch("presentation.profile_routes.ProfileService")
def test_update_profile_success(
    mock_profile_service_cls,
    mock_user_service_cls,
    mock_get_db,
    mock_get_current_user,
    mock_db,
    mock_user,
    common_args,
    avatar_file,
):
    mock_get_db.return_value = mock_db
    mock_get_current_user.return_value = mock_user

    mock_user_service = Mock()
    mock_user_service.get_user_by_id.return_value = mock_user
    mock_user_service_cls.return_value = mock_user_service

    # mock ProfileService.get_profile_by_user_id return existing profile
    existing_profile = valid_profile_response
    mock_profile_service = Mock()
    mock_profile_service.get_profile_by_user_id.return_value = existing_profile
    mock_profile_service.update_profile.return_value = valid_profile_response
    mock_profile_service_cls.return_value = mock_profile_service

    response = update_profile(avatar=avatar_file, db=mock_db, user=mock_user, **common_args)
    assert isinstance(response, ProfileResponse)
    mock_profile_service.update_profile.assert_called_once()


@patch("presentation.profile_routes.get_current_user")
@patch("presentation.profile_routes.get_db")
@patch("presentation.profile_routes.UserService")
@patch("presentation.profile_routes.ProfileService")
def test_update_profile_user_not_found(
    mock_profile_service_cls,
    mock_user_service_cls,
    mock_get_db,
    mock_get_current_user,
    mock_db,
    mock_user,
    common_args,
):
    mock_get_db.return_value = mock_db
    mock_get_current_user.return_value = mock_user

    mock_user_service = Mock()
    mock_user_service.get_user_by_id.side_effect = ValueError("User not found")
    mock_user_service_cls.return_value = mock_user_service

    with pytest.raises(HTTPException) as exc_info:
        update_profile(avatar=None, db=mock_db, user=mock_user, **common_args)
    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == "User not found"


@patch("presentation.profile_routes.get_current_user")
@patch("presentation.profile_routes.get_db")
@patch("presentation.profile_routes.UserService")
@patch("presentation.profile_routes.ProfileService")
def test_update_profile_no_existing_profile(
    mock_profile_service_cls,
    mock_user_service_cls,
    mock_get_db,
    mock_get_current_user,
    mock_db,
    mock_user,
    common_args,
):
    mock_get_db.return_value = mock_db
    mock_get_current_user.return_value = mock_user

    mock_user_service = Mock()
    mock_user_service.get_user_by_id.return_value = mock_user
    mock_user_service_cls.return_value = mock_user_service

    mock_profile_service = Mock()
    mock_profile_service.get_profile_by_user_id.side_effect = ValueError("Profile not found")
    mock_profile_service_cls.return_value = mock_profile_service

    with pytest.raises(HTTPException) as exc_info:
        update_profile(avatar=None, db=mock_db, user=mock_user, **common_args)
    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == "Profile not found"


@patch("presentation.profile_routes.get_current_user")
@patch("presentation.profile_routes.get_db")
@patch("presentation.profile_routes.UserService")
@patch("presentation.profile_routes.ProfileService")
def test_view_profile_success(
    mock_profile_service_cls,
    mock_user_service_cls,
    mock_get_db,
    mock_get_current_user,
    mock_db,
    mock_user,
):
    mock_get_db.return_value = mock_db
    mock_get_current_user.return_value = mock_user

    mock_user_service = Mock()
    mock_user_service.get_user_by_id.return_value = mock_user
    mock_user_service_cls.return_value = mock_user_service

    mock_profile_service = Mock()
    mock_profile_service.get_profile_by_user_id.return_value = valid_profile_response
    mock_profile_service_cls.return_value = mock_profile_service

    response = view_profile(db=mock_db, user=mock_user)
    assert isinstance(response, ProfileResponse)


@patch("presentation.profile_routes.get_current_user")
@patch("presentation.profile_routes.get_db")
@patch("presentation.profile_routes.UserService")
def test_view_profile_user_not_found(mock_user_service_cls, mock_get_db, mock_get_current_user, mock_db, mock_user):
    mock_get_db.return_value = mock_db
    mock_get_current_user.return_value = mock_user

    mock_user_service = Mock()
    mock_user_service.get_user_by_id.side_effect = ValueError("User not found")
    mock_user_service_cls.return_value = mock_user_service

    with pytest.raises(HTTPException) as exc_info:
        view_profile(db=mock_db, user=mock_user)
    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == "User not found"
