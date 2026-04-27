import pytest
from unittest.mock import MagicMock, patch
from application.activity_service import ActivityService
from application.models.activites import ActivityResponse


@pytest.fixture
def mock_activity_repo():
    return MagicMock()


@pytest.fixture
def service(mock_activity_repo):
    return ActivityService(mock_activity_repo)


def test_get_all_activities(service, mock_activity_repo):
    # given mock activities
    mock_activities = [
        ActivityResponse(
            id=1, title="Chess Club", description="Learn chess.", url="http://example.com/chess", type="club"
        ),
        ActivityResponse(
            id=2, title="Robotics", description="Build robots.", url="http://example.com/robots", type="club"
        ),
    ]
    mock_activity_repo.get_all_activities.return_value = mock_activities

    # when the service method is called
    result = service.get_all_activities()

    # then the result matches and the repository's method is called once
    assert result == mock_activities
    mock_activity_repo.get_all_activities.assert_called_once()


@patch("application.activity_service.recommend_by_text")
def test_get_recommendations(mock_recommend_by_text, service, mock_activity_repo):
    # given mock recommended activities and mock user input
    mock_recommend_by_text.return_value = [{"id": "1", "score": 0.9}, {"id": "2", "score": 0.85}]

    returned_activities = [
        ActivityResponse(
            id=1, title="Chess Club", description="Learn chess.", url="http://example.com/chess", type="club"
        ),
        ActivityResponse(
            id=2, title="Robotics", description="Build robots.", url="http://example.com/robots", type="club"
        ),
    ]

    user_id = 1

    user_input = {
        "program_of_study": "Computer Science",
        "career_interest": "AI",
        "previous_experiences": "Internship",
        "certifications": "AWS",
    }

    mock_activity_repo.get_recommended_activities.return_value = returned_activities
    mock_vectors = {"1": [0.1, 0.2], "2": [0.3, 0.4]}
    mock_vectorizer = MagicMock()
    mock_vectorizer.transform.return_value = MagicMock()

    # when the service method is called
    result = service.get_recommendations(user_id, user_input, mock_vectors, mock_vectorizer)

    # then the result matches and the repository's activity and the service's recommender method is called once
    assert result == returned_activities
    mock_recommend_by_text.assert_called_once_with(user_input, mock_vectors, mock_vectorizer, top_k=20)
    mock_activity_repo.get_recommended_activities.assert_called_once_with(user_id, [1, 2])
