import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database.entities.activity import ActivityEntity
from database.entities.association import profile_activity
from database.activity_database import ActivityDatabase
from database.database import Base


@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:", echo=False)

    # Remove schema for SQLite testing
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
def activity_db(db_session):
    return ActivityDatabase(db=db_session)


def create_activity(db_session, title, description="Test desc", url="http://test.url", type_="default"):
    activity = ActivityEntity(
        title=title,
        description=description,
        url=url,
        type=type_,
    )
    db_session.add(activity)
    db_session.commit()
    return activity


def test_get_all_activities(activity_db, db_session):
    a1 = create_activity(db_session, "Football")
    a2 = create_activity(db_session, "Chess")

    results = activity_db.get_all_activities().all()

    assert {a.title for a in results} == {"Football", "Chess"}


def test_get_recommended_activities(activity_db, db_session):
    user_id = 1

    a1 = create_activity(db_session, "Football")
    a2 = create_activity(db_session, "Chess")
    a3 = create_activity(db_session, "Swimming")

    # user participated in a1 and a3
    db_session.execute(profile_activity.insert().values(profile_id=user_id, activity_id=a1.id))
    db_session.execute(profile_activity.insert().values(profile_id=user_id, activity_id=a3.id))
    db_session.commit()

    candidate_ids = [a1.id, a2.id, a3.id]

    recommended = activity_db.get_recommended_activities(user_id, candidate_ids)

    assert len(recommended) == 1
    assert recommended[0].title == "Chess"


def test_get_activities_by_ids(activity_db, db_session):
    a1 = create_activity(db_session, "Football")
    a2 = create_activity(db_session, "Chess")

    results = activity_db.get_activities_by_ids([a1.id])

    assert len(results) == 1
    assert results[0].title == "Football"
