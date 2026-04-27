import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database.entities.course import CourseEntity
from database.course_database import CourseDatabase
from database.database import Base


@pytest.fixture
def db_session():
    """Provide a clean in-memory SQLite session for each test."""
    engine = create_engine("sqlite:///:memory:", echo=False)

    # SQLite does not support schema, remove schema during testing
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
def course_db(db_session):
    """Fixture to provide a CourseDatabase instance."""
    return CourseDatabase(db=db_session)


def create_course(
    db_session,
    code,
    name,
    faculty,
    level,
    delivery,
    terms,
    uoc,
):
    """Helper to insert a course into the test database."""
    course = CourseEntity(code=code, name=name, faculty=faculty, level=level, delivery=delivery, terms=terms, uoc=uoc)
    db_session.add(course)
    db_session.commit()
    return course


def test_get_all_courses_filters(course_db, db_session):
    # Arrange
    c1 = create_course(db_session, "CS101", "Intro to CS", "Engineering", "Bachelor", "Online", "Term1", "6")
    c2 = create_course(db_session, "MATH201", "Advanced Math", "Science", "Master", "OnCampus", "Term2", "6")

    # Act & Assert - No filters
    results = course_db.get_all_courses().all()
    assert {c.code for c in results} == {"CS101", "MATH201"}

    # Act & Assert - Filter by code (exact match)
    code_results = course_db.get_all_courses(search="CS101").all()
    assert [c.code for c in code_results] == ["CS101"]

    # Act & Assert - Filter by name (case-insensitive)
    search_results = course_db.get_all_courses(search="intro").all()
    assert {c.code for c in search_results} == {"CS101"}
    search_results_case = course_db.get_all_courses(search="InTrO").all()
    assert {c.code for c in search_results_case} == {"CS101"}

    # Act & Assert - Filter by faculty (case-insensitive)
    faculty_results = course_db.get_all_courses(search="science").all()
    assert {c.code for c in faculty_results} == {"MATH201"}
    faculty_results_case = course_db.get_all_courses(search="ScIeNcE").all()
    assert {c.code for c in faculty_results_case} == {"MATH201"}

    # Act & Assert - No match
    no_results = course_db.get_all_courses(search="Rust").all()
    assert no_results == []


def test_get_recommended_courses_filters(course_db, db_session):
    # Arrange
    c1 = create_course(db_session, "CS101", "Intro to CS", "Engineering", "Bachelor", "Online", "Term1", "6")
    c2 = create_course(db_session, "MATH201", "Advanced Math", "Science", "Master", "OnCampus", "Term2", "6")
    ids = [c1.id, c2.id]

    # Act & Assert - No filters
    results = course_db.get_recommended_courses(ids).all()
    assert {c.code for c in results} == {"CS101", "MATH201"}

    # Act & Assert - Filter by search (case-insensitive)
    search_results = course_db.get_recommended_courses(ids, search="intro").all()
    assert {c.code for c in search_results} == {"CS101"}
    search_results_case = course_db.get_recommended_courses(ids, search="InTrO").all()
    assert {c.code for c in search_results_case} == {"CS101"}

    # Act & Assert - No match
    no_results = course_db.get_recommended_courses(ids, search="Rust").all()
    assert no_results == []


def test_get_courses_by_ids_exact(course_db, db_session):
    # Arrange
    c1 = create_course(db_session, "CS101", "Intro to CS", "Engineering", "Bachelor", "Online", "Term1", "6")
    c2 = create_course(db_session, "MATH201", "Advanced Math", "Science", "Master", "OnCampus", "Term2", "6")

    # Act
    results = course_db.get_courses_by_ids([c1.id, c2.id])

    # Assert - Exact set match
    assert {c.code for c in results} == {"CS101", "MATH201"}
