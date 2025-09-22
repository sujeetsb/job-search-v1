#!/usr/bin/env python3
"""
Create test data for the AI-Powered Job Search application
"""

import json
import uuid
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.core.database import get_session_local, engine
from app.models.models import Base, User, JobPosting, Resume, Preference, Application, Notification
from app.core.security import get_password_hash

def create_simple_test_data():
    """Create simple test data for development and testing"""
    print("🔄 Creating simple test data...")

    # Ensure tables exist - use get_engine() to initialize engine properly
    from app.core.database import get_engine
    engine = get_engine()
    Base.metadata.create_all(bind=engine)
    print("✅ Tables ensured")

    # Get database session
    SessionLocal = get_session_local()
    db: Session = SessionLocal()

    try:
        # --- Users ---
        print("👤 Creating test users...")

        admin_user = User(
            id=str(uuid.uuid4()),
            name="Admin User",
            email="admin@jobsearch.com",
            password_hash=get_password_hash("admin123"),
            role="admin",
            is_active=True
        )
        db.add(admin_user)

        users = []
        for i in range(1, 4):
            user = User(
                id=str(uuid.uuid4()),
                name=f"Test User {i}",
                email=f"user{i}@example.com",
                password_hash=get_password_hash("password123"),
                role="user",
                is_active=True
            )
            db.add(user)
            users.append(user)

        db.commit()
        print(f"✅ Created {len(users) + 1} users")

        # --- Job Postings ---
        print("💼 Creating sample job postings...")
        sample_jobs = [
            {
                "title": "Senior Python Developer",
                "company": "TechCorp Inc",
                "location": "San Francisco, CA",
                "description": "We are looking for a senior Python developer with 5+ years of experience...",
                "requirements": "Python, Django, FastAPI, PostgreSQL, AWS, Docker, Kubernetes",
                "salary_min": 120000,
                "salary_max": 160000,
                "salary_currency": "USD",
                "job_type": "full-time",
                "remote": True,
                "source": "indeed",
                "source_id": "indeed_1",
                "url": "https://indeed.com/viewjob?jk=123456",
                "skills_required": ["Python", "Django", "FastAPI", "PostgreSQL", "AWS", "Docker"],
                "experience_level": "senior",
                "is_active": True
            },
            {
                "title": "Frontend React Developer",
                "company": "StartupXYZ",
                "location": "New York, NY",
                "description": "Join our growing team as a React developer...",
                "requirements": "React, JavaScript, TypeScript, HTML, CSS, Git",
                "salary_min": 80000,
                "salary_max": 120000,
                "salary_currency": "USD",
                "job_type": "full-time",
                "remote": False,
                "source": "linkedin",
                "source_id": "linkedin_1",
                "url": "https://linkedin.com/jobs/view/123456",
                "skills_required": ["React", "JavaScript", "TypeScript", "HTML", "CSS"],
                "experience_level": "mid",
                "is_active": True
            },
            {
                "title": "Data Scientist",
                "company": "DataCorp",
                "location": "Remote",
                "description": "We need a data scientist to help us build ML models...",
                "requirements": "Python, Machine Learning, Pandas, NumPy, Scikit-learn, TensorFlow",
                "salary_min": 100000,
                "salary_max": 140000,
                "salary_currency": "USD",
                "job_type": "full-time",
                "remote": True,
                "source": "glassdoor",
                "source_id": "glassdoor_1",
                "url": "https://glassdoor.com/job-listing/123456",
                "skills_required": ["Python", "Machine Learning", "Pandas", "NumPy", "Scikit-learn"],
                "experience_level": "senior",
                "is_active": True
            }
        ]

        jobs_created = []
        for i, job_data in enumerate(sample_jobs):
            job = JobPosting(
                id=str(uuid.uuid4()),
                **job_data,
                created_at=datetime.now() - timedelta(days=i),
                updated_at=datetime.now() - timedelta(days=i)
            )
            db.add(job)
            jobs_created.append(job)

        db.commit()
        print(f"✅ Created {len(jobs_created)} job postings")

        # --- Resumes ---
        print("📄 Creating sample resumes...")
        sample_resume_data = {
            "skills": ["Python", "JavaScript", "React", "Node.js", "PostgreSQL", "AWS", "Docker"],
            "experience_years": 3,
            "education": ["Bachelor of Computer Science"],
            "previous_companies": ["TechStart Inc", "WebDev Solutions"],
            "certifications": ["AWS Certified Developer", "Google Cloud Professional"],
            "languages": ["English", "Spanish"],
            "summary": "Experienced full-stack developer with 3+ years of experience in web development and cloud technologies."
        }

        for i, user in enumerate(users):
            resume = Resume(
                id=str(uuid.uuid4()),
                user_id=user.id,
                filename=f"resume_{i+1}.pdf",
                file_path=f"uploads/resumes/{user.id}/resume.pdf",
                file_size=1024000,
                parsed_data=json.dumps(sample_resume_data),
                created_at=datetime.now() - timedelta(days=5)
            )
            db.add(resume)

        db.commit()
        print(f"✅ Created {len(users)} sample resumes")

        # --- Preferences ---
        print("⚙️ Creating user preferences...")
        for i, user in enumerate(users):
            preference = Preference(
                id=str(uuid.uuid4()),
                user_id=user.id,
                job_types=["full-time", "contract"],
                locations=["San Francisco, CA", "New York, NY", "Remote"],
                salary_min=80000,
                salary_max=120000,
                skills=["Python", "JavaScript", "React", "Node.js"],
                remote_only=False,
                auto_apply_enabled=False,
                email_notifications=True,
                created_at=datetime.now() - timedelta(days=3),
                updated_at=datetime.now() - timedelta(days=1)
            )
            db.add(preference)

        db.commit()
        print(f"✅ Created {len(users)} user preferences")

        # --- Applications ---
        print("📝 Creating sample applications...")
        jobs_for_apps = db.query(JobPosting).limit(2).all()
        for i, user in enumerate(users[:2]):
            if i < len(jobs_for_apps):
                application = Application(
                    id=str(uuid.uuid4()),
                    user_id=user.id,
                    job_posting_id=jobs_for_apps[i].id,
                    status="applied",
                    cover_letter=f"Dear Hiring Manager,\nI am interested in {jobs_for_apps[i].title} at {jobs_for_apps[i].company}.\nBest regards,\n{user.name}",
                    auto_applied=False,
                    applied_at=datetime.now() - timedelta(days=2),
                    updated_at=datetime.now() - timedelta(days=2)
                )
                db.add(application)

        db.commit()
        print(f"✅ Created sample applications")

        # --- Notifications ---
        print("🔔 Creating sample notifications...")
        notification_templates = [
            {"title": "New Job Match Found!", "message": "We found a new job that matches your profile.", "type": "job_match"},
            {"title": "Application Status Update", "message": "Your application status has been updated.", "type": "application_update"},
            {"title": "Welcome!", "message": "Welcome to our job search platform.", "type": "system"}
        ]

        for i, user in enumerate(users):
            for j, template in enumerate(notification_templates):
                notification = Notification(
                    id=str(uuid.uuid4()),
                    user_id=user.id,
                    title=template["title"],
                    message=template["message"],
                    type=template["type"],
                    is_read=(j == 0),
                    created_at=datetime.now() - timedelta(days=j+1)
                )
                db.add(notification)

        db.commit()
        print(f"✅ Created sample notifications")

        print("\n🎉 Test data creation completed!")
        print("Admin: admin@jobsearch.com / admin123")
        for i, user in enumerate(users):
            print(f"User {i+1}: {user.email} / password123")

    except Exception as e:
        print(f"❌ Error creating test data: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    create_simple_test_data()
