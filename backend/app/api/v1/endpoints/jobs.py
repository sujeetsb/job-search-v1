from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc
from app.core.database import get_db
from app.core.security import get_current_user, require_admin
from app.models.models import User, JobPosting, Resume, Preference
from app.schemas.job import JobPostingResponse, JobSearch, JobRecommendation, JobFetchRequest
from app.services.job_matcher import JobMatcherService
from typing import List, Optional
import math

router = APIRouter()

@router.get("/recommended", response_model=List[JobRecommendation])
async def get_recommended_jobs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    limit: int = Query(20, ge=1, le=100)
):
    # Get user's resume and preferences
    user_resume = db.query(Resume).filter(Resume.user_id == current_user.id).first()
    user_preferences = db.query(Preference).filter(Preference.user_id == current_user.id).first()
    
    if not user_resume or not user_resume.parsed_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please upload and parse a resume first"
        )
    
    # Get active job postings
    jobs = db.query(JobPosting).filter(JobPosting.is_active == True).limit(limit * 2).all()
    
    # Use job matcher service to get recommendations
    matcher_service = JobMatcherService()
    recommendations = await matcher_service.get_job_recommendations(
        user_resume.parsed_data,
        user_preferences.__dict__ if user_preferences else {},
        jobs
    )
    
    return recommendations[:limit]

@router.get("/search", response_model=List[JobPostingResponse])
async def search_jobs(
    query: Optional[str] = Query(None),
    location: Optional[str] = Query(None),
    job_type: Optional[str] = Query(None),
    remote: Optional[bool] = Query(None),
    salary_min: Optional[int] = Query(None),
    salary_max: Optional[int] = Query(None),
    skills: Optional[str] = Query(None),
    experience_level: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Build query filters
    filters = [JobPosting.is_active == True]
    
    if query:
        filters.append(
            or_(
                JobPosting.title.ilike(f"%{query}%"),
                JobPosting.description.ilike(f"%{query}%"),
                JobPosting.company.ilike(f"%{query}%")
            )
        )
    
    if location:
        filters.append(JobPosting.location.ilike(f"%{location}%"))
    
    if job_type:
        filters.append(JobPosting.job_type == job_type)
    
    if remote is not None:
        filters.append(JobPosting.remote == remote)
    
    if salary_min:
        filters.append(JobPosting.salary_min >= salary_min)
    
    if salary_max:
        filters.append(JobPosting.salary_max <= salary_max)
    
    if skills:
        skill_list = [skill.strip() for skill in skills.split(",")]
        for skill in skill_list:
            filters.append(JobPosting.skills_required.contains([skill]))
    
    if experience_level:
        filters.append(JobPosting.experience_level == experience_level)
    
    # Get total count for pagination
    total_count = db.query(JobPosting).filter(and_(*filters)).count()
    
    # Get paginated results
    offset = (page - 1) * limit
    jobs = db.query(JobPosting).filter(and_(*filters)).order_by(desc(JobPosting.created_at)).offset(offset).limit(limit).all()
    
    return [JobPostingResponse.from_orm(job) for job in jobs]

@router.get("/{job_id}", response_model=JobPostingResponse)
async def get_job_details(
    job_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = db.query(JobPosting).filter(JobPosting.id == job_id).first()
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )
    
    return JobPostingResponse.from_orm(job)

@router.post("/fetch", response_model=dict)
async def fetch_jobs(
    fetch_request: JobFetchRequest,
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    from app.services.job_fetcher import JobFetcherService
    
    fetcher_service = JobFetcherService()
    results = await fetcher_service.fetch_jobs(
        sources=fetch_request.sources,
        keywords=fetch_request.keywords,
        location=fetch_request.location,
        max_pages=fetch_request.max_pages
    )
    
    # Save jobs to database
    saved_count = 0
    for job_data in results:
        # Check if job already exists
        existing_job = db.query(JobPosting).filter(
            JobPosting.source == job_data.get("source"),
            JobPosting.source_id == job_data.get("source_id")
        ).first()
        
        if not existing_job:
            job = JobPosting(**job_data)
            db.add(job)
            saved_count += 1
    
    db.commit()
    
    return {
        "message": f"Fetched {len(results)} jobs, saved {saved_count} new jobs",
        "total_fetched": len(results),
        "new_jobs_saved": saved_count
    }

@router.delete("/{job_id}")
async def delete_job(
    job_id: str,
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    job = db.query(JobPosting).filter(JobPosting.id == job_id).first()
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )
    
    db.delete(job)
    db.commit()
    
    return {"message": "Job deleted successfully"}
