from unittest.mock import MagicMock, patch

import pytest

from application.models.user import UserLogin, UserCreate
from application.user_service import UserService


@pytest.fixture
def mock_user_repo():
    return MagicMock()


@pytest.fixture
def mock_user_service(mock_user_repo):
    return UserService(mock_user_repo)


@pytest.fixture
def mock_user_login():
    return UserLogin(email="test@example.com", password="password")


def test_get_user_by_id(mock_user_service, mock_user_repo):
    # given mock user
    mock_user = MagicMock()
    mock_user_repo.get_user_by_id.return_value = mock_user

    # when the service method is called
    result = mock_user_service.get_user_by_id(1)

    # then the result matches and the repository's method is called once
    assert result == mock_user
    assert mock_user_repo.get_user_by_id.call_count == 1


def test_register_user(mock_user_service, mock_user_repo):
    mock_user_repo.get_user_by_email.return_value = None

    mock_input = UserCreate(email="test@example.com", password="password", confirm_password="password")

    mock_user_repo.create_user.return_value = mock_input

    result = mock_user_service.register_user(mock_input)

    assert result == mock_input
    mock_user_repo.get_user_by_email.assert_called_once_with(mock_input.email)
    mock_user_repo.create_user.assert_called_once()


@patch("application.user_service.verify_password")
def test_login(mock_verify_password, mock_user_service, mock_user_repo, mock_user_login):
    mock_db_user = MagicMock()
    mock_db_user.email = mock_user_login.email
    mock_db_user.password = "hashed_pw"

    mock_user_repo.get_user_by_email.return_value = mock_db_user
    mock_verify_password.return_value = True

    result = mock_user_service.login(mock_user_login)

    assert result.email == mock_user_login.email
    mock_user_repo.get_user_by_email.assert_called_once_with(mock_user_login.email)
    mock_verify_password.assert_called_once_with(mock_user_login.password, mock_db_user.password)
