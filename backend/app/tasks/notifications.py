from celery import current_task
from app.core.celery import celery_app
from app.services.notification_service import NotificationService
from app.core.database import SessionLocal
from app.models.models import User, Application, Notification
from typing import List, Dict, Any
import asyncio

@celery_app.task
def send_daily_job_digest():
    """Send daily job digest to all users"""
    try:
        db = SessionLocal()
        try:
            users = db.query(User).filter(User.is_active == True).all()
            notification_service = NotificationService()
            
            for user in users:
                # Get user preferences
                from app.models.models import Preference
                preferences = db.query(Preference).filter(Preference.user_id == user.id).first()
                
                if not preferences or not preferences.email_notifications:
                    continue
                
                # Get recent jobs that match user preferences
                from app.models.models import JobPosting
                recent_jobs = db.query(JobPosting).filter(
                    JobPosting.is_active == True
                ).order_by(JobPosting.created_at.desc()).limit(10).all()
                
                if recent_jobs:
                    # Convert jobs to dict format
                    jobs_data = []
                    for job in recent_jobs:
                        jobs_data.append({
                            "title": job.title,
                            "company": job.company,
                            "location": job.location,
                            "url": job.url
                        })
                    
                    # Send digest email
                    asyncio.run(
                        notification_service.send_daily_job_digest(
                            user_email=user.email,
                            user_name=user.name,
                            jobs=jobs_data
                        )
                    )
                    
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error in send_daily_job_digest: {e}")

@celery_app.task
def send_application_reminders():
    """Send reminders for applications that need follow-up"""
    try:
        from datetime import datetime, timedelta
        
        db = SessionLocal()
        try:
            # Find applications that are older than 7 days and still in 'applied' status
            cutoff_date = datetime.utcnow() - timedelta(days=7)
            old_applications = db.query(Application).filter(
                Application.status == "applied",
                Application.applied_at < cutoff_date
            ).all()
            
            notification_service = NotificationService()
            
            for application in old_applications:
                user = db.query(User).filter(User.id == application.user_id).first()
                job = db.query(JobPosting).filter(JobPosting.id == application.job_posting_id).first()
                
                if user and job:
                    # Create notification
                    notification = Notification(
                        user_id=user.id,
                        title="Application Follow-up Reminder",
                        message=f"Your application for {job.title} at {job.company} has been pending for a week. Consider following up.",
                        type="reminder"
                    )
                    db.add(notification)
                    
                    # Send email if user has email notifications enabled
                    from app.models.models import Preference
                    preferences = db.query(Preference).filter(Preference.user_id == user.id).first()
                    
                    if preferences and preferences.email_notifications:
                        asyncio.run(
                            notification_service.send_application_status_notification(
                                user_email=user.email,
                                user_name=user.name,
                                job_title=job.title,
                                company=job.company,
                                status="follow_up_reminder",
                                application_url=f"https://your-app.com/dashboard/applications/{application.id}"
                            )
                        )
            
            db.commit()
            print(f"Sent reminders for {len(old_applications)} applications")
            
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error in send_application_reminders: {e}")

@celery_app.task
def process_notification_queue():
    """Process queued notifications"""
    try:
        db = SessionLocal()
        try:
            # Get unprocessed notifications
            pending_notifications = db.query(Notification).filter(
                Notification.is_read == False
            ).limit(100).all()
            
            notification_service = NotificationService()
            
            for notification in pending_notifications:
                user = db.query(User).filter(User.id == notification.user_id).first()
                
                if user:
                    # Send email notification
                    asyncio.run(
                        notification_service.send_email(
                            to_email=user.email,
                            subject=notification.title,
                            html_content=f"<p>{notification.message}</p>",
                            text_content=notification.message
                        )
                    )
                    
                    # Mark as processed (in a real app, you'd have a separate processed flag)
                    notification.is_read = True
            
            db.commit()
            print(f"Processed {len(pending_notifications)} notifications")
            
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error in process_notification_queue: {e}")
