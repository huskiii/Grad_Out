import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database.entities.profile import ProfileEntity
from database.entities.skill import SkillEntity
from database.entities.career_interest import CareerInterestEntity
from database.database import Base
from database.profile_database import ProfileDatabase


@pytest.fixture
def db_session():
    # use SQLite for test
    engine = create_engine("sqlite:///:memory:", echo=False)

    # remove schema
    for table in Base.metadata.tables.values():
        table.schema = None

    TestingSessionLocal = sessionmaker(bind=engine)
    Base.metadata.create_all(engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def profile_db(db_session):
    """Fixture: create ProfileDatabase instance"""
    return ProfileDatabase(db=db_session)


def test_create_and_get_profile(profile_db):
    profile = ProfileEntity(
        program_of_study="CS",
        work_experiences="Intern at Company",
        certification="AWS",
        avatar_path="/path/to/avatar.png",
        soft_skills="teamwork,communication",
        user_id=1,
        career_interest_id=None,
    )
    created_profile = profile_db.create_profile(profile)

    assert created_profile.id is not None
    assert created_profile.program_of_study == "CS"

    fetched = profile_db.get_profile_by_user_id(1)
    assert fetched is not None
    assert fetched.program_of_study == "CS"

    fetched_by_id = profile_db.get_profile_by_id(created_profile.id)
    assert fetched_by_id.id == created_profile.id


def test_update_profile(profile_db):
    profile = ProfileEntity(
        program_of_study="Before",
        work_experiences="",
        certification="",
        avatar_path="/path.png",
        soft_skills="",
        user_id=2,
        career_interest_id=None,
    )
    profile_db.create_profile(profile)

    # 修改
    profile.program_of_study = "After"
    updated = profile_db.update_profile(profile)
    assert updated.program_of_study == "After"


def test_get_technical_skills_by_career_interest_id(profile_db, db_session):
    ci = CareerInterestEntity(name="Data Science")
    skill = SkillEntity(name="Python")
    skill.career_interest = [ci]  # many to many
    db_session.add(ci)
    db_session.add(skill)
    db_session.commit()

    skills = profile_db.get_technical_skills_by_career_interest_id(ci.id)
    assert len(skills) == 1
    assert skills[0].name == "Python"
