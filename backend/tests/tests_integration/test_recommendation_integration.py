import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.database import get_db, Base
from main import app
from util.auth_dependencies import get_current_user
from database.entities.user import UserEntity
from database.entities.career_interest import CareerInterestEntity
from database.entities.skill import SkillEntity
from database.entities.activity import ActivityEntity
from database.entities.profile import ProfileEntity
from database.entities.alumni import AlumniEntity


# Create test database connection
@pytest.fixture(scope="session")
def connection():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    connection = engine.connect()

    # Remove schema from tables
    for table in Base.metadata.tables.values():
        table.schema = None

    # Create all tables in the test database
    Base.metadata.create_all(bind=connection)

    yield connection

    # Close the test database connection
    connection.close()


# Create test database session and initialize test data
@pytest.fixture(scope="function")
def db_session(connection):
    TestingSessionLocal = sessionmaker(bind=connection, autocommit=False, autoflush=False)
    session = TestingSessionLocal()

    # Initialize test user
    user = UserEntity(id=1, email="test@example.com", password="hashedpassword")
    session.add(user)

    # Initialize career interests
    career_interest_1 = CareerInterestEntity(id=1, name="Software Developer")
    career_interest_2 = CareerInterestEntity(id=2, name="Data Scientist")
    session.add_all([career_interest_1, career_interest_2])

    # Initialize skills
    skill1 = SkillEntity(id=1, name="Python")
    skill2 = SkillEntity(id=2, name="Java")
    skill3 = SkillEntity(id=3, name="SQL")
    session.add_all([skill1, skill2, skill3])

    # Initialize activities
    activity1 = ActivityEntity(
        id=1, title="Coding Club", description="A club for coding enthusiasts", url="", type="club"
    )
    activity2 = ActivityEntity(
        id=2, title="Volunteer Work", description="A work for volunteer work", url="", type="work"
    )
    session.add_all([activity1, activity2])

    # Initialize testimonials
    testimonial1 = AlumniEntity(
        id=1,
        name="Alumni1",
        career="Developer",
        degree="Computer Science",
        testimonial="Great experience",
        photo_path="test.jpg",
    )
    testimonial2 = AlumniEntity(
        id=2, name="Alumni2", career="Scientist", degree="Data Science", testimonial="Helpful", photo_path="test.jpg"
    )
    session.add_all([testimonial1, testimonial2])

    profile = ProfileEntity(
        id=1,
        user_id=1,
        program_of_study="Computer Science",
        career_interest_id=46,
        work_experiences="3 years at ABC",
        certification="AWS Certified",
        avatar_path="test.jpg",
        soft_skills="communication,teamwork",
        technical_skills=[skill1, skill2],
        campus_activities=[activity1],
    )
    session.add(profile)
    session.commit()

    yield session

    session.rollback()
    session.close()
    for table in reversed(Base.metadata.sorted_tables):
        session.execute(table.delete())
    session.commit()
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


@pytest.fixture(scope="function", autouse=True)
def override_get_current_user_fixture():
    def override_get_current_user():
        return {"user_id": 1}

    app.dependency_overrides[get_current_user] = override_get_current_user
    yield
    app.dependency_overrides.pop(get_current_user, None)


@pytest.fixture(scope="function")
def client():
    return TestClient(app)


def test_recommendation_endpoints(client, db_session):
    with TestClient(app) as client:
        # recommend testimonials
        response = client.get("api/testimonial/recommendTestiomonial")
        assert response.status_code == 200
        testimonials = response.json()["items"]
        assert isinstance(testimonials, list)
        assert len(testimonials) >= 1

        response = client.get("api/testimonial/first_recommend_alumni")
        assert response.status_code == 200
        first_testimonial = response.json()
        assert first_testimonial["id"] == 2
        assert first_testimonial["degree"] == "Data Science"

        # recommend courses
        response = client.get("api/course/recommendCourse")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert isinstance(data["items"], list)
        if data["items"]:
            first_item = data["items"][0]
            assert "id" in first_item
            assert "name" in first_item

        # recommend activities
        response = client.get("api/activity/recommendActivity")
        assert response.status_code == 200
