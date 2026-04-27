import pytest
from unittest.mock import Mock, patch
from fastapi import HTTPException
from presentation.activity_routes import (
    get_all_activities,
    get_recommendations,
    get_the_first_activity_recommendation,
)
from sqlalchemy.orm import Session
from fastapi.requests import Request
from types import SimpleNamespace


@pytest.fixture
def mock_db():
    return Mock(spec=Session)


@pytest.fixture
def mock_user():
    return {"user_id": 1}


@pytest.fixture
def mock_request():
    mock_req = Mock(spec=Request)
    mock_req.app.extra = {
        "activity_vector_data": {
            "vectors": Mock(),
            "vectorizer": Mock(),
        }
    }
    return mock_req


@patch("presentation.activity_routes.paginate")
@patch("presentation.activity_routes.ActivityService")
@patch("presentation.activity_routes.ActivityRepository")
def test_get_all_activities(mock_activity_repo_cls, mock_activity_service_cls, mock_paginate, mock_db):
    mock_activity_repo = Mock()
    mock_activity_service = Mock()

    mock_activity_repo_cls.return_value = mock_activity_repo
    mock_activity_service_cls.return_value = mock_activity_service

    fake_query = Mock(name="FAKE_QUERY")
    mock_activity_service.get_all_activities.return_value = fake_query

    mock_paginate.return_value = {
        "items": ["fake_activity1", "fake_activity2"],
        "total": 2,
        "page": 1,
        "size": 10,
    }

    result = get_all_activities(db=mock_db)

    mock_paginate.assert_called_once_with(fake_query)
    assert result["items"] == ["fake_activity1", "fake_activity2"]
    assert result["total"] == 2
    mock_activity_service.get_all_activities.assert_called_once_with()


@patch("presentation.activity_routes.get_current_user")
@patch("presentation.activity_routes.ProfileService")
@patch("presentation.activity_routes.ProfileRepository")
@patch("presentation.activity_routes.SkillRepository")
@patch("presentation.activity_routes.ActivityRepository")
@patch("presentation.activity_routes.CareerInterestRepository")
@patch("presentation.activity_routes.ActivityService")
def test_get_recommendations_success(
    mock_activity_service_cls,
    mock_career_repo_cls,
    mock_activity_repo_cls,
    mock_skill_repo_cls,
    mock_profile_repo_cls,
    mock_profile_service_cls,
    mock_get_current_user,
    mock_request,
    mock_db,
    mock_user,
):
    mock_get_current_user.return_value = mock_user

    # Mock repositories and services
    mock_profile_repo = Mock()
    mock_profile_service = Mock()
    mock_skill_repo = Mock()
    mock_activity_repo = Mock()
    mock_career_repo = Mock()
    mock_activity_service = Mock()

    mock_profile_repo_cls.return_value = mock_profile_repo
    mock_profile_service_cls.return_value = mock_profile_service
    mock_skill_repo_cls.return_value = mock_skill_repo
    mock_activity_repo_cls.return_value = mock_activity_repo
    mock_career_repo_cls.return_value = mock_career_repo
    mock_activity_service_cls.return_value = mock_activity_service

    mock_profile_service.get_profile_by_user_id.return_value = Mock(
        program_of_study="CS",
        career_interest_id=1,
        work_experiences="exp",
        certification="cert",
        technical_skill=[
            SimpleNamespace(name="skill1"),
            SimpleNamespace(name="skill2"),
        ],
    )
    mock_career_repo.get_career_interest_by_id.return_value = "career_interest_obj"
    mock_activity_service.get_recommendations.return_value = ["activity1", "activity2"]

    result = get_recommendations(
        request=mock_request,
        db=mock_db,
        user=mock_user,
    )

    assert result == ["activity1", "activity2"]
    mock_activity_service.get_recommendations.assert_called_once()


@patch("presentation.activity_routes.get_current_user")
@patch("presentation.activity_routes.get_recommendations")
def test_get_the_first_activity_recommendation_success(
    mock_get_recommendations,
    mock_get_current_user,
    mock_request,
    mock_db,
    mock_user,
):
    mock_get_current_user.return_value = mock_user
    mock_get_recommendations.return_value = ["act1", "act2"]

    response = get_the_first_activity_recommendation(
        request=mock_request,
        db=mock_db,
        user=mock_user,
    )
    assert response == "act1"


@patch("presentation.activity_routes.get_current_user")
@patch("presentation.activity_routes.get_recommendations")
def test_get_the_first_activity_recommendation_no_results(
    mock_get_recommendations,
    mock_get_current_user,
    mock_request,
    mock_db,
    mock_user,
):
    mock_get_current_user.return_value = mock_user
    mock_get_recommendations.return_value = []

    with pytest.raises(HTTPException) as exc_info:
        get_the_first_activity_recommendation(
            request=mock_request,
            db=mock_db,
            user=mock_user,
        )
    assert exc_info.value.status_code == 404
