from celery import current_task
from app.core.celery import celery_app
from app.services.job_fetcher import JobFetcherService
from app.services.job_matcher import JobMatcherService
from app.services.notification_service import NotificationService
from app.core.database import SessionLocal
from app.models.models import User, JobPosting, Preference
from typing import List, Dict, Any
import asyncio

@celery_app.task
def fetch_jobs_periodically():
    """Periodic task to fetch new jobs from external sources"""
    try:
        fetcher = JobFetcherService()
        
        # Default keywords for job fetching
        keywords = ["software engineer", "developer", "python", "javascript", "react"]
        
        # Fetch jobs from multiple sources
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        jobs = loop.run_until_complete(
            fetcher.fetch_jobs(
                sources=["indeed", "linkedin", "glassdoor"],
                keywords=keywords,
                max_pages=3
            )
        )
        
        # Save jobs to database
        db = SessionLocal()
        try:
            saved_count = 0
            for job_data in jobs:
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
            print(f"Fetched {len(jobs)} jobs, saved {saved_count} new jobs")
            
        finally:
            db.close()
            loop.close()
            
    except Exception as e:
        print(f"Error in fetch_jobs_periodically: {e}")

@celery_app.task
def match_jobs_for_users():
    """Match new jobs with user preferences and send notifications"""
    try:
        db = SessionLocal()
        try:
            # Get all active users with preferences
            users = db.query(User).filter(User.is_active == True).all()
            
            for user in users:
                preferences = db.query(Preference).filter(Preference.user_id == user.id).first()
                if not preferences:
                    continue
                
                # Get user's resume for matching
                from app.models.models import Resume
                resume = db.query(Resume).filter(Resume.user_id == user.id).first()
                if not resume or not resume.parsed_data:
                    continue
                
                # Get recent jobs
                recent_jobs = db.query(JobPosting).filter(
                    JobPosting.is_active == True
                ).order_by(JobPosting.created_at.desc()).limit(50).all()
                
                # Match jobs
                matcher = JobMatcherService()
                recommendations = asyncio.run(
                    matcher.get_job_recommendations(
                        resume.parsed_data,
                        preferences.__dict__,
                        recent_jobs
                    )
                )
                
                # Send notifications for high-quality matches
                notification_service = NotificationService()
                for rec in recommendations[:5]:  # Top 5 matches
                    if rec.confidence_score > 0.7:  # High confidence matches
                        asyncio.run(
                            notification_service.send_job_match_notification(
                                user_email=user.email,
                                user_name=user.name,
                                job_title=rec.job.title,
                                company=rec.job.company,
                                match_reasons=rec.match_reasons,
                                job_url=rec.job.url or "#"
                            )
                        )
                        
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error in match_jobs_for_users: {e}")

@celery_app.task
def cleanup_old_jobs():
    """Clean up old inactive jobs"""
    try:
        from datetime import datetime, timedelta
        
        db = SessionLocal()
        try:
            # Mark jobs older than 30 days as inactive
            cutoff_date = datetime.utcnow() - timedelta(days=30)
            old_jobs = db.query(JobPosting).filter(
                JobPosting.created_at < cutoff_date,
                JobPosting.is_active == True
            ).all()
            
            for job in old_jobs:
                job.is_active = False
            
            db.commit()
            print(f"Marked {len(old_jobs)} old jobs as inactive")
            
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error in cleanup_old_jobs: {e}")
