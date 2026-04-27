import pytest
from unittest.mock import MagicMock

from application.models.profile import ProfileCreate, ProfileUpdate
from application.profile_service import ProfileService
from database.entities.career_interest import CareerInterestEntity
from database.entities.skill import SkillEntity
from database.entities.profile import ProfileEntity
from database.entities.activity import ActivityEntity


@pytest.fixture
def mock_repositories():
    """Fixture to create mock repositories for all tests"""
    return {
        "skill_repo": MagicMock(),
        "profile_repo": MagicMock(),
        "activity_repo": MagicMock(),
        "career_interest_repo": MagicMock(),
    }


@pytest.fixture
def service(mock_repositories):
    return ProfileService(
        profile_repository=mock_repositories["profile_repo"],
        skill_repository=mock_repositories["skill_repo"],
        activity_repository=mock_repositories["activity_repo"],
        career_interest_repository=mock_repositories["career_interest_repo"],
    )


@pytest.fixture
def mock_technical_skills():
    """Fixture to create mock technical skills"""
    return [
        SkillEntity(id=1, name="Python"),
        SkillEntity(id=2, name="C++"),
        SkillEntity(id=3, name="Django"),
        SkillEntity(id=4, name="Shell"),
        SkillEntity(id=5, name="JavaScript"),
        SkillEntity(id=6, name="Java"),
    ]


@pytest.fixture
def mock_profile_create():
    """Fixture to create a mock ProfileCreate object"""
    return ProfileCreate(
        program_of_study="Master of IT",
        career_interest_id=1,
        work_experiences="During my undergraduate studies in Computer Science, I developed a strong foundation in programming, algorithms, and software development through coursework and hands-on projects. I worked on a team project to design a web-based task management application using Python (Django) and JavaScript, which enhanced my skills in full-stack development and collaboration using Git. Additionally, I interned as a junior developer at Google, where I contributed to building and optimizing RESTful APIs and improved my understanding of agile methodologies. I also independently developed a mobile app for local event tracking using Flutter, which was published on the Google Play Store, further solidifying my interest in software engineering. These experiences, combined with my passion for problem-solving and creating user-focused solutions, have prepared me to excel in the Master of IT program and pursue a career as a software engineer.",
        certification="Python Institute PCAP: Certified Associate in Python Programming",
        avatar_path="/file/avatar.png",
        technical_skill_ids=[1, 2, 3],
        soft_skills=["Communication", "Leadership"],
        campus_activity_ids=[],
    )


@pytest.fixture
def mock_profile_entity():
    """Fixture to create a mock ProfileEntity object"""
    mock_profile_entity = ProfileEntity(
        id=1,
        program_of_study="Master of IT",
        career_interest_id=1,
        work_experiences="Some work experience",
        certification="Some certification",
        avatar_path="/file/avatar.png",
        user_id=1,
        soft_skills="Communication,Leadership",
    )
    mock_profile_entity.technical_skills = [
        SkillEntity(id=1, name="Python"),
        SkillEntity(id=2, name="C++"),
        SkillEntity(id=3, name="Django"),
    ]
    mock_profile_entity.campus_activities = []
    return mock_profile_entity


def test_create_profile_success(service, mock_repositories, mock_technical_skills, mock_profile_create):
    """Test successful profile creation"""
    # configure the mock skill repo to return the technical skills
    mock_repositories["profile_repo"].get_profile_by_user_id.return_value = None

    mock_repositories["skill_repo"].get_skills_by_ids.return_value = mock_technical_skills
    mock_repositories["activity_repo"].get_activities_by_ids.return_value = []

    technical_skills = [
        SkillEntity(id=1, name="Python"),
        SkillEntity(id=2, name="C++"),
        SkillEntity(id=3, name="Django"),
    ]
    # create expected profile entity that would be returned by repository
    expected_profile_entity = ProfileEntity(
        id=1,
        program_of_study=mock_profile_create.program_of_study,
        career_interest_id=mock_profile_create.career_interest_id,
        work_experiences=mock_profile_create.work_experiences,
        certification=mock_profile_create.certification,
        avatar_path=mock_profile_create.avatar_path,
        user_id=1,
        soft_skills="Communication,Leadership",
    )
    expected_profile_entity.technical_skills = technical_skills
    expected_profile_entity.campus_activities = []

    # configure the mock profile repo to return the expected entity
    mock_repositories["profile_repo"].create_profile.return_value = expected_profile_entity

    # call the real service and get the result
    case_result = service.create_profile(user_id=1, profile=mock_profile_create)

    # verify that the repository methods were called correctly
    mock_repositories["skill_repo"].get_skills_by_ids.assert_called_once_with([1, 2, 3])
    mock_repositories["activity_repo"].get_activities_by_ids.assert_called_once_with([])
    mock_repositories["profile_repo"].create_profile.assert_called_once()

    # assert that the result has the expected structure
    assert case_result.id == 1
    assert case_result.program_of_study == mock_profile_create.program_of_study
    assert case_result.career_interest_id == mock_profile_create.career_interest_id
    assert case_result.work_experiences == mock_profile_create.work_experiences
    assert case_result.certification == mock_profile_create.certification
    assert case_result.avatar_path == mock_profile_create.avatar_path
    assert case_result.user_id == 1
    assert len(case_result.soft_skills) == 2
    assert len(case_result.technical_skill) == 3
    assert len(case_result.campus_activity) == 0


def test_create_existed_profile_failure(
    service, mock_repositories, mock_technical_skills, mock_profile_create, mock_profile_entity
):
    """Test create existed profile failure case"""
    mock_repositories["profile_repo"].get_profile_by_user_id.return_value = mock_profile_entity

    with pytest.raises(ValueError):
        service.create_profile(user_id=1, profile=mock_profile_create)


def test_get_all_career_interests(service, mock_repositories):
    """Test getting all career interests"""
    # mock career interest entities
    mock_career_interests = [
        CareerInterestEntity(id=1, name="IT"),
        CareerInterestEntity(id=2, name="Data Science"),
        CareerInterestEntity(id=3, name="Cybersecurity"),
    ]

    mock_repositories["career_interest_repo"].get_all_career_interests.return_value = mock_career_interests

    # call the service method
    result = service.get_all_career_interests()

    # verify the repository method was called
    mock_repositories["career_interest_repo"].get_all_career_interests.assert_called_once()

    # assert the result
    assert len(result) == 3
    assert result[0].id == 1
    assert result[0].name == "IT"
    assert result[1].id == 2
    assert result[1].name == "Data Science"
    assert result[2].id == 3
    assert result[2].name == "Cybersecurity"


def test_get_profile_by_user_id(service, mock_profile_entity, mock_repositories):
    """Test getting profile by user ID"""
    mock_repositories["profile_repo"].get_profile_by_user_id.return_value = mock_profile_entity

    # call the service method
    result = service.get_profile_by_user_id(user_id=1)

    # verify the repository method was called
    mock_repositories["profile_repo"].get_profile_by_user_id.assert_called_once_with(1)

    # assert the result
    assert result.id == 1
    assert result.program_of_study == "Master of IT"
    assert result.user_id == 1
    assert len(result.soft_skills) == 2
    assert len(result.technical_skill) == 3


def test_get_technical_skills_by_career_interest_id(service, mock_repositories, mock_technical_skills):
    """Test getting technical skills by career interest ID"""
    mock_repositories["profile_repo"].get_technical_skills_by_career_interest_id.return_value = mock_technical_skills

    # call the service method
    result = service.get_technical_skills_by_career_interest_id(career_interest_id=1)

    # verify the repository method was called
    mock_repositories["profile_repo"].get_technical_skills_by_career_interest_id.assert_called_once_with(1)

    # assert the result
    assert len(result) == 6
    assert result[0].id == 1
    assert result[0].name == "Python"
    assert result[1].id == 2
    assert result[1].name == "C++"
    assert result[2].id == 3
    assert result[2].name == "Django"
    assert result[3].id == 4
    assert result[3].name == "Shell"
    assert result[4].id == 5
    assert result[4].name == "JavaScript"
    assert result[5].id == 6
    assert result[5].name == "Java"


def test_update_profile(mock_profile_entity, mock_repositories, mock_technical_skills):
    """Test updating a profile"""
    # create mock profile update data
    profile_update = ProfileUpdate(
        id=1,
        program_of_study="Updated Master of IT",
        career_interest_id=2,
        work_experiences="Updated work experience",
        certification="Updated certification",
        soft_skills=["Communication", "Leadership", "Teamwork"],
        technical_skill_ids=[1, 2, 3, 4],
        campus_activity_ids=[1, 2],
        avatar_path="/file/updated_avatar.png",
    )

    # create original profile entity
    original_profile_entity = mock_profile_entity
    technical_skills = [
        SkillEntity(id=1, name="Python"),
        SkillEntity(id=2, name="C++"),
        SkillEntity(id=3, name="Django"),
        SkillEntity(id=4, name="Flask"),
    ]

    # configure mocks
    mock_repositories["profile_repo"].get_profile_by_id.return_value = original_profile_entity
    mock_repositories["skill_repo"].get_skills_by_ids.return_value = technical_skills
    mock_repositories["activity_repo"].get_activities_by_ids.return_value = [
        ActivityEntity(id=1, title="Activity 1", description="desc1", url="http://example.com/1", type="club"),
        ActivityEntity(id=2, title="Activity 2", description="desc2", url="http://example.com/2", type="seminar"),
    ]
    mock_repositories["profile_repo"].update_profile.return_value = original_profile_entity

    service = ProfileService(
        profile_repository=mock_repositories["profile_repo"],
        skill_repository=mock_repositories["skill_repo"],
        activity_repository=mock_repositories["activity_repo"],
        career_interest_repository=mock_repositories["career_interest_repo"],
    )

    # call the service method
    result = service.update_profile(profile_update)

    # verify the repository methods were called
    mock_repositories["profile_repo"].get_profile_by_id.assert_called_once_with(1)
    mock_repositories["skill_repo"].get_skills_by_ids.assert_called_once_with([1, 2, 3, 4])
    mock_repositories["activity_repo"].get_activities_by_ids.assert_called_once_with([1, 2])
    mock_repositories["profile_repo"].update_profile.assert_called_once()

    # assert the result
    assert result is not None


def test_get_skill_gaps_by_user_id(service, mock_repositories, mock_profile_entity, mock_technical_skills):
    """Test getting skill gaps by user ID"""

    # Arrange: mock dependencies
    mock_repositories["profile_repo"].get_profile_by_user_id.return_value = mock_profile_entity
    mock_repositories["profile_repo"].get_technical_skills_by_career_interest_id.return_value = mock_technical_skills

    # Act: call the service method
    result = service.get_skill_gaps_by_user_id(user_id=1)

    # Assert: repository methods were called with correct parameters
    mock_repositories["profile_repo"].get_profile_by_user_id.assert_called_once_with(1)
    mock_repositories["profile_repo"].get_technical_skills_by_career_interest_id.assert_called_once_with(1)

    # Assert: skill gaps are computed correctly
    expected_gap_names = {"Shell", "JavaScript", "Java"}
    result_names = {skill.name for skill in result}
    assert result_names == expected_gap_names
    assert len(result) == len(expected_gap_names)


def test_create_profile_already_exists(service, mock_repositories, mock_profile_create, mock_profile_entity):
    mock_repositories["profile_repo"].get_profile_by_user_id.return_value = mock_profile_entity

    with pytest.raises(ValueError) as excinfo:
        service.create_profile(user_id=1, profile=mock_profile_create)
    assert "Profile already exists" in str(excinfo.value)


def test_create_profile_career_interest_not_exists(service, mock_repositories, mock_profile_create):
    mock_repositories["profile_repo"].get_profile_by_user_id.return_value = None
    mock_repositories["skill_repo"].get_skills_by_ids.return_value = []
    mock_repositories["activity_repo"].get_activities_by_ids.return_value = []
    mock_repositories["career_interest_repo"].get_career_interest_by_id.side_effect = ValueError()

    with pytest.raises(ValueError) as excinfo:
        service.create_profile(user_id=1, profile=mock_profile_create)
    assert "Career interest not exists" in str(excinfo.value)


def test_get_profile_by_user_id_not_found(service, mock_repositories):
    mock_repositories["profile_repo"].get_profile_by_user_id.return_value = None

    with pytest.raises(ValueError) as excinfo:
        service.get_profile_by_user_id(user_id=999)
    assert "Profile not found" in str(excinfo.value)
