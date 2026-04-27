from fastapi import APIRouter
from presentation.user_routes import router as user_router
from presentation.profile_routes import router as profile_router
from presentation.testimonial_routes import router as testimonial_router
from presentation.activity_routes import router as activity_router
from presentation.course_routes import router as course_router

api_router = APIRouter()
api_router.include_router(user_router, prefix="/user", tags=["User"])
api_router.include_router(profile_router, prefix="/profile", tags=["Profile"])
api_router.include_router(testimonial_router, prefix="/testimonial", tags=["Testimonial"])
api_router.include_router(activity_router, prefix="/activity", tags=["Activity"])
api_router.include_router(course_router, prefix="/course", tags=["Course"])
