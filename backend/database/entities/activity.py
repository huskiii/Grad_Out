from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship

from database.database import Base
from database.entities.association import profile_activity


class ActivityEntity(Base):
    __tablename__ = "activity"
    __table_args__ = {"schema": "gradout"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(50), nullable=False)
    description = Column(Text, nullable=False)
    url = Column(Text, nullable=False)
    type = Column(Text, nullable=False)

    profiles = relationship("ProfileEntity", secondary=profile_activity, back_populates="campus_activities")
