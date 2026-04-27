from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from database.database import Base
from database.entities.association import profile_skill, career_interest_skill
from database.entities.alumni import alumni_skill


class SkillEntity(Base):
    __tablename__ = "skill"
    __table_args__ = {"schema": "gradout"}

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    profiles = relationship("ProfileEntity", secondary=profile_skill, back_populates="technical_skills")
    career_interest = relationship(
        "CareerInterestEntity", secondary=career_interest_skill, back_populates="technical_skills"
    )
    alumni = relationship("AlumniEntity", secondary=alumni_skill, back_populates="skills")
