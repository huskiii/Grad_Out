from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, func
from database.database import Base


class CourseEntity(Base):
    __tablename__ = "course"
    __table_args__ = {"schema": "gradout"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(50), nullable=False)
    name = Column(String(200), nullable=False)
    uoc = Column(Integer, nullable=False)
    faculty = Column(String(100), nullable=False)
    level = Column(String(50), nullable=False)
    terms = Column(String(50), nullable=True)
    delivery = Column(String(50), nullable=False)
    prerequisites = Column(Text, nullable=True)
    overview = Column(Text, nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = Column(TIMESTAMP, server_default=func.current_timestamp())
