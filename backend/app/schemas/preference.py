from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID

class PreferenceCreate(BaseModel):
    job_types: Optional[List[str]] = None
    locations: Optional[List[str]] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    skills: Optional[List[str]] = None
    remote_only: bool = False
    auto_apply_enabled: bool = False
    email_notifications: bool = True

class PreferenceResponse(BaseModel):
    id: UUID
    user_id: UUID
    job_types: Optional[List[str]] = None
    locations: Optional[List[str]] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    skills: Optional[List[str]] = None
    remote_only: bool = False
    auto_apply_enabled: bool = False
    email_notifications: bool = True
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class PreferenceUpdate(BaseModel):
    job_types: Optional[List[str]] = None
    locations: Optional[List[str]] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    skills: Optional[List[str]] = None
    remote_only: Optional[bool] = None
    auto_apply_enabled: Optional[bool] = None
    email_notifications: Optional[bool] = None
