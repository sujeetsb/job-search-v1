from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user, require_admin
from app.models.models import User, Application, JobPosting
from app.schemas.application import ApplicationCreate, ApplicationResponse, ApplicationUpdate
from typing import List
from uuid import UUID

router = APIRouter()

@router.post("/apply", response_model=ApplicationResponse)
async def apply_to_job(
    application_data: ApplicationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Check if job exists
    job = db.query(JobPosting).filter(JobPosting.id == application_data.job_posting_id).first()
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )
    
    # Check if user already applied to this job
    existing_application = db.query(Application).filter(
        Application.user_id == current_user.id,
        Application.job_posting_id == application_data.job_posting_id
    ).first()
    
    if existing_application:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You have already applied to this job"
        )
    
    # Create application
    application = Application(
        user_id=current_user.id,
        job_posting_id=application_data.job_posting_id,
        cover_letter=application_data.cover_letter,
        auto_applied=application_data.auto_applied,
        status="applied"
    )
    
    db.add(application)
    db.commit()
    db.refresh(application)
    
    # Include job posting details in response
    application_dict = ApplicationResponse.from_orm(application).dict()
    application_dict["job_posting"] = {
        "id": str(job.id),
        "title": job.title,
        "company": job.company,
        "location": job.location,
        "url": job.url
    }
    
    return ApplicationResponse(**application_dict)

@router.get("/{user_id}", response_model=List[ApplicationResponse])
async def get_user_applications(
    user_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Users can only see their own applications, admins can see all
    if current_user.role != "admin" and current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    applications = db.query(Application).filter(Application.user_id == user_id).all()
    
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

@router.get("/", response_model=List[ApplicationResponse])
async def get_my_applications(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    applications = db.query(Application).filter(Application.user_id == current_user.id).all()
    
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

@router.put("/{application_id}", response_model=ApplicationResponse)
async def update_application(
    application_id: UUID,
    application_update: ApplicationUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    application = db.query(Application).filter(Application.id == application_id).first()
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )
    
    # Users can only update their own applications, admins can update any
    if current_user.role != "admin" and application.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    if application_update.status is not None:
        application.status = application_update.status
    
    if application_update.cover_letter is not None:
        application.cover_letter = application_update.cover_letter
    
    db.commit()
    db.refresh(application)
    
    # Include job posting details
    job = db.query(JobPosting).filter(JobPosting.id == application.job_posting_id).first()
    app_dict = ApplicationResponse.from_orm(application).dict()
    if job:
        app_dict["job_posting"] = {
            "id": str(job.id),
            "title": job.title,
            "company": job.company,
            "location": job.location,
            "url": job.url
        }
    
    return ApplicationResponse(**app_dict)

@router.delete("/{application_id}")
async def delete_application(
    application_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    application = db.query(Application).filter(Application.id == application_id).first()
    if not application:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )
    
    # Users can only delete their own applications, admins can delete any
    if current_user.role != "admin" and application.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    db.delete(application)
    db.commit()
    
    return {"message": "Application deleted successfully"}
