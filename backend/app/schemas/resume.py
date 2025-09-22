from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime
from uuid import UUID

class ResumeCreate(BaseModel):
    filename: str
    file_path: str
    file_size: int

class ResumeResponse(BaseModel):
    id: UUID
    user_id: UUID
    filename: str
    file_path: str
    file_size: int
    parsed_data: Optional[Dict[str, Any]] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class ResumeUpdate(BaseModel):
    parsed_data: Optional[Dict[str, Any]] = None

class ParsedResumeData(BaseModel):
    skills: List[str]
    experience_years: int
    education: List[str]
    previous_companies: List[str]
    certifications: List[str]
    languages: List[str]
    summary: str
