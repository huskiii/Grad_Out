import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database.entities.career_interest import CareerInterestEntity
from database.career_interest_database import CareerInterestDatabase
from database.database import Base


@pytest.fixture
def db_session():
    """Provide a clean in-memory SQLite session for each test."""
    engine = create_engine("sqlite:///:memory:", echo=False)

    # SQLite does not support schema; remove schema during testing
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
def career_interest_db(db_session):
    """Fixture to provide a CareerInterestDatabase instance."""
    return CareerInterestDatabase(db=db_session)


def create_career_interest(db_session, name):
    """Helper to insert a career interest."""
    ci = CareerInterestEntity(name=name)
    db_session.add(ci)
    db_session.commit()
    return ci


def test_get_all_career_interests(career_interest_db, db_session):
    ci1 = create_career_interest(db_session, "Software Engineering")
    ci2 = create_career_interest(db_session, "Data Science")

    results = career_interest_db.get_all_career_interests()

    names = {c.name for c in results}
    assert names == {"Software Engineering", "Data Science"}


def test_get_career_interest_by_id(career_interest_db, db_session):
    ci1 = create_career_interest(db_session, "Software Engineering")

    # Exist
    result = career_interest_db.get_career_interest_by_id(ci1.id)
    assert result is not None
    assert result.name == "Software Engineering"

    # Not found
    none_result = career_interest_db.get_career_interest_by_id(9999)
    assert none_result is None
