import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database.entities.alumni import AlumniEntity
from database.entities.skill import SkillEntity
from database.testimonial_database import TestimonialDatabase
from database.database import Base


@pytest.fixture
def db_session():
    """Provide a clean in-memory SQLite session for each test function."""
    engine = create_engine("sqlite:///:memory:", echo=False)

    # remove schema during testing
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
def testimonial_db(db_session):
    """Fixture to provide a TestimonialDatabase instance."""
    return TestimonialDatabase(db=db_session)


def create_alumni_with_skill(db_session, name, skill_name, degree, testimonial="Great!", career="Engineer"):
    """Helper to insert an alumni with a specific skill."""
    skill = SkillEntity(name=skill_name)
    alumni = AlumniEntity(
        name=name,
        photo_path="/fake/path.jpg",
        testimonial=testimonial,
        degree=degree,
        career=career,
        skills=[skill],
    )
    db_session.add_all([skill, alumni])
    db_session.commit()
    return alumni


def test_get_all_testimonials_filters(testimonial_db, db_session):
    create_alumni_with_skill(db_session, "Alice", "Python", "Bachelor of Science")
    create_alumni_with_skill(db_session, "Bob", "Java", "Master of Computer Science")

    # No filters
    results = testimonial_db.get_all_testimonials()
    assert {a.name for a in results} == {"Alice", "Bob"}

    # Filter by skill
    python_results = testimonial_db.get_all_testimonials(skill="Python")
    assert [a.name for a in python_results] == ["Alice"]
    assert all(any(s.name == "Python" for s in a.skills) for a in python_results)

    # Filter by degree
    bachelor_results = testimonial_db.get_all_testimonials(degree="Bachelor of Science")
    assert [a.degree for a in bachelor_results] == ["Bachelor of Science"]

    # Search
    search_results = testimonial_db.get_all_testimonials(search="engineer")
    assert set(a.name for a in search_results) == {"Alice", "Bob"}
    search_results_case = testimonial_db.get_all_testimonials(search="EnGiNeEr")
    assert {a.name for a in search_results_case} == {"Alice", "Bob"}

    # No matches
    no_results = testimonial_db.get_all_testimonials(skill="Rust")
    assert no_results == []


def test_get_recommended_testimonials_filters(testimonial_db, db_session):
    alice = create_alumni_with_skill(db_session, "Alice", "Python", "Bachelor of Science")
    bob = create_alumni_with_skill(db_session, "Bob", "Java", "Master of Computer Science")
    ids = [alice.id, bob.id]

    # No filters
    results = testimonial_db.get_recommended_testimonials(ids)
    assert {a.name for a in results} == {"Alice", "Bob"}

    # Filter by skill
    python_results = testimonial_db.get_recommended_testimonials(ids, skill="Python")
    assert [a.name for a in python_results] == ["Alice"]

    # Filter by degree
    bachelor_results = testimonial_db.get_recommended_testimonials(ids, degree="Bachelor of Science")
    assert [a.name for a in bachelor_results] == ["Alice"]

    # Search
    search_results = testimonial_db.get_recommended_testimonials(ids, search="bob")
    assert [a.name for a in search_results] == ["Bob"]
    search_results_case = testimonial_db.get_recommended_testimonials(ids, search="BoB")
    assert [a.name for a in search_results_case] == ["Bob"]

    # No matches
    no_results = testimonial_db.get_recommended_testimonials(ids, skill="Steve")
    assert no_results == []


def test_get_degree_by_alumni_exact(testimonial_db, db_session):
    create_alumni_with_skill(db_session, "Alice", "Python", "Bachelor of Science")
    create_alumni_with_skill(db_session, "Bob", "Java", "Master of Computer Science")

    degrees = testimonial_db.get_degree_by_alumni()

    assert set(degrees) == {"Bachelor of Science", "Master of Computer Science"}
