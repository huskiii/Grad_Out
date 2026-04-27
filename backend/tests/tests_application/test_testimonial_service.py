from unittest.mock import MagicMock, patch

import pytest

from application.testimonial_service import TestimonialService
from application.models.testimonials import TestimonialResponse, RecommendedTestimonialResponse


@pytest.fixture
def mock_testimonial_repo():
    """Fixture for mocking TestimonialRepository class"""
    return MagicMock()


@pytest.fixture
def mock_skill_repo():
    return MagicMock()


@pytest.fixture
def service(mock_testimonial_repo, mock_skill_repo):
    return TestimonialService(mock_testimonial_repo, mock_skill_repo)


@pytest.fixture
def mock_testimonials():
    """Fixture for mocking Testimonials class"""
    return [
        TestimonialResponse(
            id=1,
            name="John Doe",
            photo_path="/photos/john.png",
            testimonial="Great experience",
            degree="Computer Science",
            career="Software Engineer",
            skills=[{"id": 1, "name": "Python"}, {"id": 2, "name": "FastAPI"}],
        ),
        TestimonialResponse(
            id=2,
            name="Jane Smith",
            photo_path="/photos/jane.png",
            testimonial="Amazing support",
            degree="Business",
            career="Analyst",
            skills=[{"id": 3, "name": "Excel"}, {"id": 4, "name": "Data Analysis"}],
        ),
    ]


def test_get_all_testimonials(service, mock_testimonial_repo, mock_testimonials):
    # Given mock testimonials
    mock_testimonial_repo.get_all_testimonials.return_value = mock_testimonials

    # When
    result = service.get_all_testimonials()

    # Then
    assert result == mock_testimonials
    mock_testimonial_repo.get_all_testimonials.assert_called_once()


@patch("application.testimonial_service.recommend_by_text")
def test_get_recommendations(mock_recommend_by_text, service, mock_testimonial_repo, mock_testimonials):
    # given mock_data
    mock_recommend_by_text.return_value = [{"id": "1", "score": 0.95}, {"id": "2", "score": 0.89}]

    returned_testimonials = mock_testimonials

    user_id = 1

    user_input = {
        "program_of_study": "Computer Science",
        "career_interest": "AI",
        "previous_experiences": "Internship",
        "certifications": "AWS",
    }

    mock_testimonial_repo.get_recommended_testimonials.return_value = returned_testimonials
    mock_vectors = {"1": [0.1, 0.2], "2": [0.3, 0.4]}
    mock_vectorizer = MagicMock()
    mock_vectorizer.transform.return_value = MagicMock()

    # when
    result = service.get_recommendations(user_input, mock_vectors, mock_vectorizer)

    # then
    assert len(result) == 2
    assert all(isinstance(r, RecommendedTestimonialResponse) for r in result)

    # because >0.7 maps to "high" in our categorisation
    assert result[0].score == "high"
    assert result[1].score == "high"

    mock_recommend_by_text.assert_called_once_with(user_input, mock_vectors, mock_vectorizer, top_k=20)
    mock_testimonial_repo.get_recommended_testimonials.assert_called_once_with([1, 2], None, None, None)
