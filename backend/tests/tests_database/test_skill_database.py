import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database.entities.skill import SkillEntity
from database.entities.profile import ProfileEntity
from database.entities.alumni import AlumniEntity

from database.skill_database import SkillDatabase
from database.database import Base


@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:", echo=False)

    for table in Base.metadata.tables.values():
        table.schema = None

    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def skill_db(db_session):
    return SkillDatabase(db=db_session)


def test_get_skill_by_id(skill_db, db_session):
    skill = SkillEntity(name="Python")
    db_session.add(skill)
    db_session.commit()

    fetched = skill_db.get_skill_by_id(skill.id)
    assert fetched is not None
    assert fetched.name == "Python"


def test_get_skills_by_ids(skill_db, db_session):
    skills = [SkillEntity(name="Java"), SkillEntity(name="C++")]
    db_session.add_all(skills)
    db_session.commit()

    ids = [s.id for s in skills]
    fetched = skill_db.get_skills_by_ids(ids)
    assert len(fetched) == 2


def test_get_all_skills(skill_db, db_session):
    skills = [SkillEntity(name="Go"), SkillEntity(name="Rust")]
    db_session.add_all(skills)
    db_session.commit()

    all_skills = skill_db.get_all_skills()
    assert len(all_skills) >= 2


def test_get_skills_by_profile_id(skill_db, db_session):
    profile = ProfileEntity(
        program_of_study="CS", work_experiences="", certification="", avatar_path="/a.png", soft_skills="", user_id=1
    )
    skill1 = SkillEntity(name="Python")
    skill2 = SkillEntity(name="SQL")

    profile.technical_skills = [skill1, skill2]

    db_session.add(profile)
    db_session.commit()

    fetched = skill_db.get_skills_by_profile_id(profile.id)
    assert len(fetched) == 2
    assert set(s.name for s in fetched) == {"Python", "SQL"}


def test_get_skills_by_alumni(skill_db, db_session):
    alumni = AlumniEntity(
        name="Alumni1",
        photo_path="/fake/path.jpg",
        testimonial="test",
        degree="Master of Information Technology",
        career="Software Engineer",
    )
    skill = SkillEntity(name="AlumniSkill")
    skill.alumni = [alumni]

    db_session.add(skill)
    db_session.commit()

    fetched = skill_db.get_skills_by_alumni()
    assert any(s.name == "AlumniSkill" for s in fetched)
