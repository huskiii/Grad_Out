import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.database import get_db, Base
from main import app
from util.auth_dependencies import get_current_user
from database.entities.user import UserEntity


@pytest.fixture(scope="session")
def connection():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    connection = engine.connect()

    for table in Base.metadata.tables.values():
        table.schema = None

    Base.metadata.create_all(bind=connection)

    yield connection

    connection.close()


@pytest.fixture(scope="function")
def db_session(connection):
    TestingSessionLocal = sessionmaker(bind=connection, autocommit=False, autoflush=False)
    session = TestingSessionLocal()

    user = UserEntity(id=1, email="test@example.com", password="hashedpassword")
    session.add(user)
    session.commit()

    yield session

    session.rollback()
    session.close()

    for table in reversed(Base.metadata.sorted_tables):
        session.execute(table.delete())
    session.commit()
    session.close()


# Override the get_db dependency to use the test database session
@pytest.fixture(scope="function", autouse=True)
def override_get_db_fixture(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.pop(get_db, None)


# Override the get_current_user dependency to return a fixed user
@pytest.fixture(scope="function", autouse=True)
def override_get_current_user_fixture():
    def override_get_current_user():
        return {"user_id": 1}

    app.dependency_overrides[get_current_user] = override_get_current_user
    yield
    app.dependency_overrides.pop(get_current_user, None)


# Create a FastAPI TestClient instance
@pytest.fixture(scope="function")
def client():
    return TestClient(app)


@pytest.fixture
def test_user_data():
    return {"email": "newuser@example.com", "password": "TestPassword123!", "confirm_password": "TestPassword123!"}


def test_register_user_success(client, db_session, test_user_data):
    response = client.post("api/user/register", json=test_user_data)

    assert response.status_code == 200
    assert response.json()["email"] == "newuser@example.com"
    assert "id" in response.json()
    assert "email" in response.json()
    assert "password" not in response.json()  # Ensure password is not returned


def test_register_user_duplicate_email(client, db_session):
    user_data = {"email": "test@example.com", "password": "TestPassword123!", "confirm_password": "TestPassword123!"}
    response = client.post("api/user/register", json=user_data)

    assert response.status_code == 401
    assert "email already exists" in response.json()["detail"].lower()


def test_login_success(client, db_session, test_user_data):
    client.post("api/user/register", json=test_user_data)
    # Test login
    login_data = {"email": "newuser@example.com", "password": "TestPassword123!"}
    response = client.post("api/user/login", json=login_data)

    assert response.status_code == 200
    assert response.json()["user"]["email"] == "newuser@example.com"
    assert "access_token" in response.json()
    assert "token_type" in response.json()


def test_login_invalid_password(client, db_session, test_user_data):
    client.post("api/user/register", json=test_user_data)

    login_data = {"email": "newuser@example.com", "password": "WrongPassword!"}
    response = client.post("/login", json=login_data)

    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_login_nonexistent_user(client, db_session):
    login_data = {"email": "nonexistent@example.com", "password": "TestPassword123!"}
    response = client.post("api/user/login", json=login_data)

    assert response.status_code == 401
    assert "email or password is incorrect" in response.json()["detail"].lower()
