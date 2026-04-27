import pytest
from unittest.mock import Mock, patch
from fastapi import HTTPException
from presentation.user_routes import register_user, login
from sqlalchemy.orm import Session
from application.models.user import UserCreate, UserResponse, UserLogin, AuthResponse


# Fixture for mock database session
@pytest.fixture
def mock_db():
    return Mock(spec=Session)


# Fixture for mock user
@pytest.fixture
def mock_user():
    return {"user_id": 1}


# Fixture for common user data for registration
@pytest.fixture
def common_user_data():
    return {"email": "testuser@example.com", "password": "TestPassword123!", "confirm_password": "TestPassword123!"}


@pytest.fixture
def valid_user_response():
    return UserResponse(id=1, email="testuser@example.com")


@pytest.fixture
def valid_auth_response(valid_user_response):
    return AuthResponse(user=valid_user_response, access_token="mocked_token", token_type="Bearer")


@patch("presentation.user_routes.get_db")
@patch("presentation.user_routes.UserService")
@patch("presentation.user_routes.UserRepository")
def test_register_user_success(
    mock_user_repository_cls,
    mock_user_service_cls,
    mock_get_db,
    mock_db,
    mock_user,
    common_user_data,
    valid_user_response,
):
    mock_get_db.return_value = mock_db

    mock_user_repository = Mock()
    mock_user_repository_cls.return_value = mock_user_repository

    mock_user_service = Mock()
    mock_user_service.register_user.return_value = valid_user_response
    mock_user_service_cls.return_value = mock_user_service

    user = UserCreate(**common_user_data)
    response = register_user(user=user, db=mock_db)

    assert isinstance(response, UserResponse)
    assert response.email == "testuser@example.com"
    assert response.id == 1
    assert "password" not in response.__dict__
    assert "confirm_password" not in response.__dict__
    mock_user_service.register_user.assert_called_once_with(user)


@patch("presentation.user_routes.get_db")
@patch("presentation.user_routes.UserService")
@patch("presentation.user_routes.UserRepository")
def test_register_user_duplicate_email(
    mock_user_repository_cls, mock_user_service_cls, mock_get_db, mock_db, mock_user, common_user_data
):
    mock_get_db.return_value = mock_db

    mock_user_repository = Mock()
    mock_user_repository_cls.return_value = mock_user_repository

    mock_user_service = Mock()
    mock_user_service.register_user.side_effect = ValueError("Email already exists")
    mock_user_service_cls.return_value = mock_user_service

    user = UserCreate(**common_user_data)
    with pytest.raises(HTTPException) as exc_info:
        register_user(user=user, db=mock_db)

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "Email already exists"
    mock_user_service.register_user.assert_called_once_with(user)


@patch("presentation.user_routes.get_db")
@patch("presentation.user_routes.UserService")
@patch("presentation.user_routes.UserRepository")
def test_register_user_mismatched_passwords(
    mock_user_repository_cls, mock_user_service_cls, mock_get_db, mock_db, mock_user, common_user_data
):
    mock_get_db.return_value = mock_db

    mock_user_repository = Mock()
    mock_user_repository_cls.return_value = mock_user_repository

    mock_user_service = Mock()
    mock_user_service.register_user.side_effect = ValueError("Email or password is incorrect")
    mock_user_service_cls.return_value = mock_user_service

    user_data = common_user_data.copy()
    user_data["confirm_password"] = "DifferentPassword!"
    user = UserCreate(**user_data)
    with pytest.raises(HTTPException) as exc_info:
        register_user(user=user, db=mock_db)

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "Email or password is incorrect"
    mock_user_service.register_user.assert_called_once_with(user)


@patch("presentation.user_routes.get_db")
@patch("presentation.user_routes.UserService")
@patch("presentation.user_routes.UserRepository")
@patch("presentation.user_routes.create_access_token")
def test_login_success(
    mock_create_access_token,
    mock_user_repository_cls,
    mock_user_service_cls,
    mock_get_db,
    mock_db,
    mock_user,
    common_user_data,
    valid_user_response,
    valid_auth_response,
):
    mock_get_db.return_value = mock_db

    mock_user_repository = Mock()
    mock_user_repository_cls.return_value = mock_user_repository

    mock_user_service = Mock()
    mock_user_service.login.return_value = valid_user_response
    mock_user_service_cls.return_value = mock_user_service

    mock_create_access_token.return_value = "mocked_token"

    user = UserLogin(email=common_user_data["email"], password=common_user_data["password"])
    response = login(user=user, db=mock_db)

    assert isinstance(response, AuthResponse)
    assert response.user.email == "testuser@example.com"
    assert response.access_token == "mocked_token"
    assert response.token_type == "Bearer"
    mock_user_service.login.assert_called_once_with(user)
    mock_create_access_token.assert_called_once_with({"user_id": valid_user_response.id})


@patch("presentation.user_routes.get_db")
@patch("presentation.user_routes.UserService")
@patch("presentation.user_routes.UserRepository")
def test_login_invalid_credentials(
    mock_user_repository_cls, mock_user_service_cls, mock_get_db, mock_db, mock_user, common_user_data
):
    mock_get_db.return_value = mock_db

    mock_user_repository = Mock()
    mock_user_repository_cls.return_value = mock_user_repository

    mock_user_service = Mock()
    mock_user_service.login.side_effect = ValueError("Email or password is incorrect")
    mock_user_service_cls.return_value = mock_user_service

    user = UserLogin(email=common_user_data["email"], password="WrongPassword!")
    with pytest.raises(HTTPException) as exc_info:
        login(user=user, db=mock_db)

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "Email or password is incorrect"
    mock_user_service.login.assert_called_once_with(user)


@patch("presentation.user_routes.get_db")
@patch("presentation.user_routes.UserService")
@patch("presentation.user_routes.UserRepository")
def test_login_nonexistent_user(
    mock_user_repository_cls, mock_user_service_cls, mock_get_db, mock_db, mock_user, common_user_data
):
    mock_get_db.return_value = mock_db

    mock_user_repository = Mock()
    mock_user_repository_cls.return_value = mock_user_repository

    mock_user_service = Mock()
    mock_user_service.login.side_effect = ValueError("Email or password is incorrect")
    mock_user_service_cls.return_value = mock_user_service

    user = UserLogin(email="nonexistent@example.com", password=common_user_data["password"])
    with pytest.raises(HTTPException) as exc_info:
        login(user=user, db=mock_db)

    assert exc_info.value.status_code == 401
    assert exc_info.value.detail == "Email or password is incorrect"
    mock_user_service.login.assert_called_once_with(user)
