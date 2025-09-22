from fastapi import APIRouter
from app.api.v1.endpoints import auth, resume, jobs, applications, notifications, preferences, admin

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(resume.router, prefix="/resume", tags=["resume"])
api_router.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
api_router.include_router(applications.router, prefix="/applications", tags=["applications"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["notifications"])
api_router.include_router(preferences.router, prefix="/preferences", tags=["preferences"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
