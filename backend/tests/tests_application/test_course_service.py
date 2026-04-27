import unittest
from unittest.mock import MagicMock, patch

import pytest

from application.course_service import CourseService
from application.models.course import CourseResponse


@pytest.fixture
def mock_course_repo():
    return MagicMock()


@pytest.fixture
def service(mock_course_repo):
    return CourseService(mock_course_repo)


@pytest.fixture
def mock_courses():
    return [
        CourseResponse(
            id=1,
            code="ACCT1501",
            name="Accounting and Financial Management 1A",
            uoc=6,
            faculty="UNSW Business School",
            level="Undergraduate",
            terms="Term 1",
            delivery="In-person",
            prerequisites=None,
            overview="Learn basic accounting.",
        ),
        CourseResponse(
            id=2,
            code="COMP1511",
            name="Programming Fundamentals",
            uoc=6,
            faculty="Engineering",
            level="Undergraduate",
            terms="Term 1",
            delivery="In-person",
            prerequisites=None,
            overview="Learn coding in C.",
        ),
    ]


def test_get_all_courses(service, mock_course_repo, mock_courses):
    # given mock courses

    mock_course_repo.get_all_courses.return_value = mock_courses

    # when the service method is called
    result = service.get_all_courses()

    # then the results match and the repository method is called once
    assert result == mock_courses
    mock_course_repo.get_all_courses.assert_called_once()


@patch("application.course_service.recommend_by_text")
def test_get_recommendations(mock_recommend_by_text, service, mock_course_repo, mock_courses):
    # given mock recommender output
    mock_recommend_by_text.return_value = [{"id": "1", "score": 0.93}, {"id": "2", "score": 0.88}]

    returned_courses = mock_courses

    user_id = 1

    user_input = {
        "program_of_study": "Commerce",
        "career_interest": "Accounting",
        "previous_experiences": "High School Business Studies",
        "certifications": "CPA Foundation",
    }

    mock_course_repo.get_recommended_courses.return_value = returned_courses
    mock_vectors = {"1": [0.1, 0.2], "2": [0.3, 0.4]}
    mock_vectorizer = MagicMock()
    mock_vectorizer.transform.return_value = MagicMock()

    # when the service method is called
    result = service.get_recommendations(user_input, mock_vectors, mock_vectorizer)

    # then the result matches and the recommender and repo methods are called once
    assert result == returned_courses
    mock_recommend_by_text.assert_called_once_with(user_input, mock_vectors, mock_vectorizer, top_k=20)

    mock_course_repo.get_recommended_courses.assert_called_once_with([1, 2], None)
