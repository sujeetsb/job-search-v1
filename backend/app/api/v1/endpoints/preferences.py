from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.models import User, Preference
from app.schemas.preference import PreferenceCreate, PreferenceResponse, PreferenceUpdate
from uuid import UUID

router = APIRouter()

@router.get("/{user_id}", response_model=PreferenceResponse)
async def get_user_preferences(
    user_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Users can only see their own preferences
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    preferences = db.query(Preference).filter(Preference.user_id == user_id).first()
    if not preferences:
        # Create default preferences if none exist
        preferences = Preference(
            user_id=user_id,
            job_types=[],
            locations=[],
            skills=[],
            remote_only=False,
            auto_apply_enabled=False,
            email_notifications=True
        )
        db.add(preferences)
        db.commit()
        db.refresh(preferences)
    
    return PreferenceResponse.from_orm(preferences)

@router.get("/", response_model=PreferenceResponse)
async def get_my_preferences(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    preferences = db.query(Preference).filter(Preference.user_id == current_user.id).first()
    if not preferences:
        # Create default preferences if none exist
        preferences = Preference(
            user_id=current_user.id,
            job_types=[],
            locations=[],
            skills=[],
            remote_only=False,
            auto_apply_enabled=False,
            email_notifications=True
        )
        db.add(preferences)
        db.commit()
        db.refresh(preferences)
    
    return PreferenceResponse.from_orm(preferences)

@router.put("/{user_id}", response_model=PreferenceResponse)
async def update_user_preferences(
    user_id: UUID,
    preference_update: PreferenceUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Users can only update their own preferences
    if current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    preferences = db.query(Preference).filter(Preference.user_id == user_id).first()
    if not preferences:
        # Create new preferences
        preferences = Preference(user_id=user_id)
        db.add(preferences)
    
    # Update fields
    if preference_update.job_types is not None:
        preferences.job_types = preference_update.job_types
    
    if preference_update.locations is not None:
        preferences.locations = preference_update.locations
    
    if preference_update.salary_min is not None:
        preferences.salary_min = preference_update.salary_min
    
    if preference_update.salary_max is not None:
        preferences.salary_max = preference_update.salary_max
    
    if preference_update.skills is not None:
        preferences.skills = preference_update.skills
    
    if preference_update.remote_only is not None:
        preferences.remote_only = preference_update.remote_only
    
    if preference_update.auto_apply_enabled is not None:
        preferences.auto_apply_enabled = preference_update.auto_apply_enabled
    
    if preference_update.email_notifications is not None:
        preferences.email_notifications = preference_update.email_notifications
    
    db.commit()
    db.refresh(preferences)
    
    return PreferenceResponse.from_orm(preferences)

@router.put("/", response_model=PreferenceResponse)
async def update_my_preferences(
    preference_update: PreferenceUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    preferences = db.query(Preference).filter(Preference.user_id == current_user.id).first()
    if not preferences:
        # Create new preferences
        preferences = Preference(user_id=current_user.id)
        db.add(preferences)
    
    # Update fields
    if preference_update.job_types is not None:
        preferences.job_types = preference_update.job_types
    
    if preference_update.locations is not None:
        preferences.locations = preference_update.locations
    
    if preference_update.salary_min is not None:
        preferences.salary_min = preference_update.salary_min
    
    if preference_update.salary_max is not None:
        preferences.salary_max = preference_update.salary_max
    
    if preference_update.skills is not None:
        preferences.skills = preference_update.skills
    
    if preference_update.remote_only is not None:
        preferences.remote_only = preference_update.remote_only
    
    if preference_update.auto_apply_enabled is not None:
        preferences.auto_apply_enabled = preference_update.auto_apply_enabled
    
    if preference_update.email_notifications is not None:
        preferences.email_notifications = preference_update.email_notifications
    
    db.commit()
    db.refresh(preferences)
    
    return PreferenceResponse.from_orm(preferences)
