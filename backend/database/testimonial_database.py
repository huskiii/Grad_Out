from sqlalchemy import or_, func, distinct
from sqlalchemy.orm import Session, Query, joinedload
from typing import List, Optional, Dict, Any
from database.entities.alumni import AlumniEntity
from database.entities.skill import SkillEntity


# database operations layer
class TestimonialDatabase:
    def __init__(self, db: Session):
        self.db = db

    def get_all_testimonials(
        self, skill: Optional[str] = None, degree: Optional[str] = None, search: Optional[str] = None
    ) -> List[AlumniEntity]:
        """Retrieve all testimonials and apply optional skill, degree or search filter."""
        query = self.db.query(AlumniEntity)

        if skill:
            query = query.filter(AlumniEntity.skills.any(SkillEntity.name == skill))

        if degree:
            query = query.filter(AlumniEntity.degree == degree)

        if search:
            ilike_search = f"%{search}%"
            query = query.filter(
                or_(
                    AlumniEntity.name.ilike(ilike_search),
                    AlumniEntity.testimonial.ilike(ilike_search),
                    AlumniEntity.career.ilike(ilike_search),
                )
            )

        return query.all()

    def get_recommended_testimonials(
        self, ids: List[int], skill: Optional[str] = None, degree: Optional[str] = None, search: Optional[str] = None
    ) -> List[AlumniEntity]:
        """Retrieve testimonials whose IDs are in the provided list and apply optional skill, degree or search filter."""
        query = self.db.query(AlumniEntity).filter(AlumniEntity.id.in_(ids))

        if skill:
            query = query.join(AlumniEntity.skills).filter(func.lower(SkillEntity.name) == skill.lower())

        if degree:
            query = query.filter(AlumniEntity.degree == degree)

        if search:
            search = f"%{search.lower()}%"
            query = query.filter(
                or_(
                    func.lower(AlumniEntity.name).like(search),
                    func.lower(AlumniEntity.testimonial).like(search),
                    func.lower(AlumniEntity.career).like(search),
                )
            )

        return query.all()

    def get_degree_by_alumni(self) -> List[str]:
        """Retrieve all distinct degrees from the alumni table."""
        result = self.db.query(distinct(AlumniEntity.degree)).all()
        return [degree[0] for degree in result if degree[0] is not None]
