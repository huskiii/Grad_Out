from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from database.database import Base
from database.entities.association import alumni_skill


class AlumniEntity(Base):
    __tablename__ = "alumni"
    __table_args__ = {"schema": "gradout"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    photo_path = Column(String(50), nullable=False)
    testimonial = Column(Text, nullable=False)
    degree = Column(String(50), nullable=False)
    career = Column(String(50), nullable=False)

    skills = relationship("SkillEntity", secondary=alumni_skill, back_populates="alumni")
