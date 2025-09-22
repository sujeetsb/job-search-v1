from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
from uuid import UUID

class JobPostingResponse(BaseModel):
    id: UUID
    title: str
    company: str
    location: Optional[str] = None
    description: Optional[str] = None
    requirements: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    salary_currency: str = "USD"
    job_type: Optional[str] = None
    remote: bool = False
    source: Optional[str] = None
    url: Optional[str] = None
    skills_required: Optional[List[str]] = None
    experience_level: Optional[str] = None
    match_score: Optional[float] = None
    is_active: bool = True
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class JobSearch(BaseModel):
    query: Optional[str] = None
    location: Optional[str] = None
    job_type: Optional[str] = None
    remote: Optional[bool] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    skills: Optional[List[str]] = None
    experience_level: Optional[str] = None
    page: int = 1
    limit: int = 20

class JobRecommendation(BaseModel):
    job: JobPostingResponse
    match_reasons: List[str]
    confidence_score: float

class JobFetchRequest(BaseModel):
    sources: List[str] = ["indeed", "linkedin", "glassdoor"]
    keywords: List[str]
    location: Optional[str] = None
    max_pages: int = 5
