from sqlalchemy import Column, Integer, String, ForeignKey
from database.database import Base


class UserEntity(Base):
    __tablename__ = "user"
    __table_args__ = {"schema": "gradout"}

    id = Column(Integer, primary_key=True)
    email = Column(String, nullable=False)
    password = Column(String, nullable=False, default="<PASSWORD>")
