from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Table
from database.database import Base

profile_skill = Table(
    "profile_skill",
    Base.metadata,
    Column("profile_id", ForeignKey("gradout.profile.id"), primary_key=True),
    Column("skill_id", ForeignKey("gradout.skill.id"), primary_key=True),
    schema="gradout",
)

profile_activity = Table(
    "profile_activity",
    Base.metadata,
    Column("profile_id", ForeignKey("gradout.profile.id"), primary_key=True),
    Column("activity_id", ForeignKey("gradout.activity.id"), primary_key=True),
    schema="gradout",
)

career_interest_skill = Table(
    "career_interest_skill",
    Base.metadata,
    Column("career_interest_id", ForeignKey("gradout.career_interest.id"), primary_key=True),
    Column("skill_id", ForeignKey("gradout.skill.id"), primary_key=True),
    schema="gradout",
)

alumni_skill = Table(
    "alumni_skill",
    Base.metadata,
    Column("alumni_id", ForeignKey("gradout.alumni.id"), primary_key=True),
    Column("skill_id", ForeignKey("gradout.skill.id"), primary_key=True),
    schema="gradout",
)
