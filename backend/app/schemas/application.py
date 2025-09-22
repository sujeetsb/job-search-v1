from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class ApplicationCreate(BaseModel):
    job_posting_id: UUID
    cover_letter: Optional[str] = None
    auto_applied: bool = False

class ApplicationResponse(BaseModel):
    id: UUID
    user_id: UUID
    job_posting_id: UUID
    status: str
    cover_letter: Optional[str] = None
    auto_applied: bool
    applied_at: datetime
    updated_at: datetime
    
    # Include job posting details
    job_posting: Optional[dict] = None
    
    class Config:
        from_attributes = True

class ApplicationUpdate(BaseModel):
    status: Optional[str] = None
    cover_letter: Optional[str] = None
