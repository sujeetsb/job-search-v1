from sqlalchemy.ext.declarative import declarative_base
from app.core.database import Base

# Import all models
from .models import User, Resume, JobPosting, Application, Notification, Preference

__all__ = ["Base", "User", "Resume", "JobPosting", "Application", "Notification", "Preference"]
