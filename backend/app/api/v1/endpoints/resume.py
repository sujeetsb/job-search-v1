from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.models import User, Resume
from app.schemas.resume import ResumeResponse, ResumeUpdate
from app.services.resume_parser import ResumeParserService
import os
import uuid
from typing import List

router = APIRouter()

@router.post("/upload", response_model=ResumeResponse)
async def upload_resume(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Validate file type
    allowed_extensions = ['.pdf', '.doc', '.docx']
    file_extension = os.path.splitext(file.filename)[1].lower()
    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file type. Only PDF, DOC, and DOCX files are allowed."
        )
    
    # Validate file size (10MB max)
    file_content = await file.read()
    if len(file_content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File too large. Maximum size is 10MB."
        )
    
    # Save file
    file_id = str(uuid.uuid4())
    file_path = f"uploads/resumes/{file_id}{file_extension}"
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    
    with open(file_path, "wb") as buffer:
        buffer.write(file_content)
    
    # Create resume record
    resume = Resume(
        user_id=current_user.id,
        filename=file.filename,
        file_path=file_path,
        file_size=len(file_content)
    )
    
    db.add(resume)
    db.commit()
    db.refresh(resume)
    
    # Parse resume in background
    try:
        parser_service = ResumeParserService()
        parsed_data = await parser_service.parse_resume(file_path)
        resume.parsed_data = parsed_data
        db.commit()
        db.refresh(resume)
    except Exception as e:
        # Log error but don't fail the upload
        print(f"Resume parsing failed: {e}")
    
    return ResumeResponse.from_orm(resume)

@router.get("/{user_id}", response_model=List[ResumeResponse])
async def get_user_resumes(
    user_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Users can only see their own resumes, admins can see all
    if current_user.role != "admin" and str(current_user.id) != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    resumes = db.query(Resume).filter(Resume.user_id == user_id).all()
    return [ResumeResponse.from_orm(resume) for resume in resumes]

@router.get("/", response_model=List[ResumeResponse])
async def get_my_resumes(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resumes = db.query(Resume).filter(Resume.user_id == current_user.id).all()
    return [ResumeResponse.from_orm(resume) for resume in resumes]

@router.put("/{resume_id}", response_model=ResumeResponse)
async def update_resume(
    resume_id: str,
    resume_update: ResumeUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )
    
    # Users can only update their own resumes
    if current_user.role != "admin" and resume.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    if resume_update.parsed_data is not None:
        resume.parsed_data = resume_update.parsed_data
    
    db.commit()
    db.refresh(resume)
    
    return ResumeResponse.from_orm(resume)

@router.delete("/{resume_id}")
async def delete_resume(
    resume_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )
    
    # Users can only delete their own resumes
    if current_user.role != "admin" and resume.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    # Delete file from filesystem
    if os.path.exists(resume.file_path):
        os.remove(resume.file_path)
    
    db.delete(resume)
    db.commit()
    
    return {"message": "Resume deleted successfully"}
