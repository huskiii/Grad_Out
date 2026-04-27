from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, TEXT
from sqlalchemy.orm import relationship

from database.database import Base
from database.entities.association import profile_skill, profile_activity


class ProfileEntity(Base):
    __tablename__ = "profile"
    __table_args__ = {"schema": "gradout"}

    id = Column(Integer, primary_key=True)
    program_of_study = Column(String, nullable=False)
    work_experiences = Column(TEXT, nullable=True)
    certification = Column(String, nullable=True)
    avatar_path = Column(String, nullable=False)
    soft_skills = Column(TEXT, nullable=False)

    user_id = Column(Integer, ForeignKey("gradout.user.id"))
    career_interest_id = Column(Integer, ForeignKey("gradout.career_interest.id"))

    technical_skills = relationship("SkillEntity", secondary=profile_skill, back_populates="profiles")
    campus_activities = relationship("ActivityEntity", secondary=profile_activity, back_populates="profiles")

    @property
    def soft_skills_list(self):
        if self.soft_skills:
            return self.soft_skills.split(",")
        return []

    @soft_skills_list.setter
    def soft_skills_list(self, skills):
        if isinstance(skills, list):
            self.soft_skills = ",".join(skills)
        else:
            self.soft_skills = skills
