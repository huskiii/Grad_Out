from sqlalchemy import Integer, Column, String
from sqlalchemy.orm import relationship

from database.database import Base
from database.entities.association import career_interest_skill


class CareerInterestEntity(Base):
    __tablename__ = "career_interest"
    __table_args__ = {"schema": "gradout"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)

    technical_skills = relationship("SkillEntity", secondary=career_interest_skill, back_populates="career_interest")
