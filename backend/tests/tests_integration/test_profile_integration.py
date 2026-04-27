import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from main import app
from database.database import Base
from database.entities.user import UserEntity
from database.entities.career_interest import CareerInterestEntity
from database.entities.skill import SkillEntity
from database.entities.activity import ActivityEntity
from util.auth_utils import create_access_token
from database.database import get_db


# create test database connection
@pytest.fixture(scope="session")
def connection():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    connection = engine.connect()

    # remove schema
    for table in Base.metadata.tables.values():
        table.schema = None

    Base.metadata.create_all(bind=connection)

    yield connection

    # close test database connection
    connection.close()


@pytest.fixture(scope="function")
def db_session(connection):
    TestingSessionLocal = sessionmaker(bind=connection, autocommit=False, autoflush=False)
    session = TestingSessionLocal()

    user = UserEntity(id=1, email="test@example.com", password="hashedpassword")
    session.add(user)

    career_interest_1 = CareerInterestEntity(id=1, name="Software Developer")
    career_interest_2 = CareerInterestEntity(id=2, name="Data Scientist")
    session.add_all([career_interest_1, career_interest_2])

    skill1 = SkillEntity(id=1, name="Python")
    skill2 = SkillEntity(id=2, name="Java")
    skill3 = SkillEntity(id=3, name="SQL")
    session.add_all([skill1, skill2, skill3])

    activity1 = ActivityEntity(
        id=1, title="Coding Club", description="A club for coding enthusiasts", url="", type="club"
    )
    activity2 = ActivityEntity(
        id=2, title="Volunteer Work", description="A work for volunteer work", url="", type="work"
    )
    session.add_all([activity1, activity2])

    session.commit()

    yield session

    session.close()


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


# @pytest.fixture(scope="function", autouse=True)
# def override_get_current_user_fixture():
#     def override_get_current_user():
#         return {"user_id": 1}
#
#     app.dependency_overrides[get_current_user] = override_get_current_user
#     yield
#     app.dependency_overrides.pop(get_current_user, None)


# create test client
@pytest.fixture(scope="function")
def client():
    return TestClient(app)


@pytest.fixture(scope="function")
def auth_header():
    # 直接生成一个 JWT token
    token = create_access_token(data={"user_id": 1})
    return {"Authorization": f"Bearer {token}"}


def test_create_view_edit_profile(client, db_session, auth_header):
    create_data = {
        "program_of_study": "Bachelor of Computer Science",
        "career_interest_id": 1,
        "work_experiences": "3 years at ABC",
        "certification": "AWS Certified",
        "soft_skills": ["communication", "teamwork"],
        "technical_skill_ids": [1, 2],
        "campus_activity_ids": [1],
    }

    response = client.post(
        "/api/profile/create",
        headers=auth_header,
        data={
            k: (v if not isinstance(v, list) else ",".join(v) if isinstance(v[0], str) else v)
            for k, v in create_data.items()
        },
        files={},
    )
    assert response.status_code == 200
    profile = response.json()
    assert profile["program_of_study"] == "Bachelor of Computer Science"

    response = client.get("/api/profile/view", headers=auth_header)
    assert response.status_code == 200
    profile_view = response.json()
    assert profile_view["program_of_study"] == "Bachelor of Computer Science"

    update_data = {
        "program_of_study": "Bachelor of Software Engineering",
        "career_interest_id": 2,
        "work_experiences": "5 years at XYZ",
        "certification": "Google Certified",
        "soft_skills": ["leadership", "creativity"],
        "technical_skill_ids": [2, 3],
        "campus_activity_ids": [2],
    }
    response = client.put(
        "/api/profile/edit",
        headers=auth_header,
        data={
            k: (v if not isinstance(v, list) else ",".join(v) if isinstance(v[0], str) else v)
            for k, v in update_data.items()
        },
        files={},
    )
    assert response.status_code == 200
    profile_updated = response.json()
    assert profile_updated["program_of_study"] == "Bachelor of Software Engineering"
