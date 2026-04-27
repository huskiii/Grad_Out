import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database.user_database import UserDatabase
from database.database import Base


@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:", echo=False)

    for table in Base.metadata.tables.values():
        table.schema = None

    Base.metadata.create_all(engine)
    TestingSessionLocal = sessionmaker(bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def user_db(db_session):
    return UserDatabase(db=db_session)


def test_create_user(user_db):
    user = user_db.create_user(email="test@example.com", password="123")
    assert user.id is not None
    assert user.email == "test@example.com"
    assert user.password == "123"


def test_get_user_by_email(user_db):
    user_db.create_user(email="findme@example.com", password="pwd")
    found = user_db.get_user_by_email("findme@example.com")
    assert found is not None
    assert found.email == "findme@example.com"


def test_get_user_by_id(user_db):
    user = user_db.create_user(email="idtest@example.com", password="pwd")
    found = user_db.get_user_by_id(user.id)
    assert found is not None
    assert found.id == user.id
