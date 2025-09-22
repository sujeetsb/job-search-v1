from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import require_admin
from app.models.models import User, Resume, JobPosting, Application, Notification
from app.schemas.auth import UserResponse
from app.schemas.resume import ResumeResponse
from app.schemas.job import JobPostingResponse
from app.schemas.application import ApplicationResponse
from app.schemas.notification import NotificationResponse
from typing import List
from uuid import UUID

router = APIRouter()

@router.get("/users", response_model=List[UserResponse])
async def get_all_users(
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    users = db.query(User).all()
    return [UserResponse.from_orm(user) for user in users]

@router.put("/users/{user_id}/role")
async def update_user_role(
    user_id: UUID,
    role: str,
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    if role not in ["user", "admin"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid role. Must be 'user' or 'admin'"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user.role = role
    db.commit()
    db.refresh(user)
    
    return {"message": f"User role updated to {role}"}

@router.delete("/users/{user_id}")
async def delete_user(
    user_id: UUID,
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    # Prevent admin from deleting themselves
    if current_user.id == user_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete your own account"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    db.delete(user)
    db.commit()
    
    return {"message": "User deleted successfully"}

@router.get("/resumes", response_model=List[ResumeResponse])
async def get_all_resumes(
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    resumes = db.query(Resume).all()
    return [ResumeResponse.from_orm(resume) for resume in resumes]

@router.get("/jobs", response_model=List[JobPostingResponse])
async def get_all_jobs(
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    jobs = db.query(JobPosting).all()
    return [JobPostingResponse.from_orm(job) for job in jobs]

@router.get("/applications", response_model=List[ApplicationResponse])
async def get_all_applications(
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    applications = db.query(Application).all()
    
    # Include job posting details
    result = []
    for app in applications:
        job = db.query(JobPosting).filter(JobPosting.id == app.job_posting_id).first()
        app_dict = ApplicationResponse.from_orm(app).dict()
        if job:
            app_dict["job_posting"] = {
                "id": str(job.id),
                "title": job.title,
                "company": job.company,
                "location": job.location,
                "url": job.url
            }
        result.append(ApplicationResponse(**app_dict))
    
    return result

@router.get("/notifications", response_model=List[NotificationResponse])
async def get_all_notifications(
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    notifications = db.query(Notification).all()
    return [NotificationResponse.from_orm(notification) for notification in notifications]

@router.get("/stats")
async def get_admin_stats(
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    total_users = db.query(User).count()
    total_jobs = db.query(JobPosting).count()
    total_applications = db.query(Application).count()
    total_resumes = db.query(Resume).count()
    
    active_jobs = db.query(JobPosting).filter(JobPosting.is_active == True).count()
    recent_applications = db.query(Application).filter(
        Application.applied_at >= func.now() - timedelta(days=7)
    ).count()
    
    return {
        "total_users": total_users,
        "total_jobs": total_jobs,
        "active_jobs": active_jobs,
        "total_applications": total_applications,
        "recent_applications": recent_applications,
        "total_resumes": total_resumes
    }
