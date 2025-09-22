from celery import current_task
from app.core.celery import celery_app
from app.services.resume_parser import ResumeParserService
from app.core.database import SessionLocal
from app.models.models import Resume
from typing import Dict, Any
import asyncio

@celery_app.task
def process_resume_async(resume_id: str):
    """Process resume asynchronously"""
    try:
        db = SessionLocal()
        try:
            resume = db.query(Resume).filter(Resume.id == resume_id).first()
            if not resume:
                print(f"Resume {resume_id} not found")
                return
            
            # Parse resume
            parser_service = ResumeParserService()
            parsed_data = asyncio.run(parser_service.parse_resume(resume.file_path))
            
            # Update resume with parsed data
            resume.parsed_data = parsed_data
            db.commit()
            
            print(f"Successfully processed resume {resume_id}")
            
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error processing resume {resume_id}: {e}")

@celery_app.task
def batch_process_resumes():
    """Process all unprocessed resumes in batch"""
    try:
        db = SessionLocal()
        try:
            # Get resumes without parsed data
            unprocessed_resumes = db.query(Resume).filter(
                Resume.parsed_data.is_(None)
            ).limit(10).all()
            
            parser_service = ResumeParserService()
            
            for resume in unprocessed_resumes:
                try:
                    # Parse resume
                    parsed_data = asyncio.run(parser_service.parse_resume(resume.file_path))
                    
                    # Update resume with parsed data
                    resume.parsed_data = parsed_data
                    db.commit()
                    
                    print(f"Successfully processed resume {resume.id}")
                    
                except Exception as e:
                    print(f"Error processing resume {resume.id}: {e}")
                    continue
            
            print(f"Batch processed {len(unprocessed_resumes)} resumes")
            
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error in batch_process_resumes: {e}")

@celery_app.task
def update_user_skills_from_resume(user_id: str):
    """Update user skills based on parsed resume data"""
    try:
        db = SessionLocal()
        try:
            # Get user's latest resume
            resume = db.query(Resume).filter(
                Resume.user_id == user_id,
                Resume.parsed_data.isnot(None)
            ).order_by(Resume.created_at.desc()).first()
            
            if not resume or not resume.parsed_data:
                print(f"No parsed resume found for user {user_id}")
                return
            
            # Extract skills from parsed data
            skills = resume.parsed_data.get("skills", [])
            
            if skills:
                # Update user preferences with extracted skills
                from app.models.models import Preference
                preferences = db.query(Preference).filter(Preference.user_id == user_id).first()
                
                if preferences:
                    # Merge with existing skills
                    existing_skills = preferences.skills or []
                    all_skills = list(set(existing_skills + skills))
                    preferences.skills = all_skills
                    db.commit()
                    
                    print(f"Updated skills for user {user_id}: {len(all_skills)} skills")
            
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error updating user skills for {user_id}: {e}")

@celery_app.task
def generate_resume_insights(resume_id: str):
    """Generate insights and recommendations for a resume"""
    try:
        db = SessionLocal()
        try:
            resume = db.query(Resume).filter(Resume.id == resume_id).first()
            if not resume or not resume.parsed_data:
                print(f"No parsed resume found for {resume_id}")
                return
            
            parsed_data = resume.parsed_data
            
            # Generate insights
            insights = {
                "total_skills": len(parsed_data.get("skills", [])),
                "experience_years": parsed_data.get("experience_years", 0),
                "education_count": len(parsed_data.get("education", [])),
                "certification_count": len(parsed_data.get("certifications", [])),
                "company_count": len(parsed_data.get("previous_companies", [])),
                "recommendations": []
            }
            
            # Add recommendations based on parsed data
            if insights["experience_years"] < 2:
                insights["recommendations"].append("Consider adding more project experience to strengthen your profile")
            
            if insights["certification_count"] == 0:
                insights["recommendations"].append("Adding relevant certifications can boost your profile")
            
            if insights["total_skills"] < 5:
                insights["recommendations"].append("Consider highlighting more technical skills in your resume")
            
            # Update resume with insights
            if not resume.parsed_data:
                resume.parsed_data = {}
            
            resume.parsed_data["insights"] = insights
            db.commit()
            
            print(f"Generated insights for resume {resume_id}")
            
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error generating insights for resume {resume_id}: {e}")
