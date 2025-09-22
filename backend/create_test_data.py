#!/usr/bin/env python3
"""
Create test data for the AI-Powered Job Search application
"""

import asyncio
import json
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.core.database import get_session_local
from app.models.models import User, JobPosting, Resume, Preference, Application, Notification
from app.core.security import get_password_hash
import uuid

def create_test_data():
    """Create test data for development and testing"""
    print("🔄 Creating test data...")
    
    # Get database session
    SessionLocal = get_session_local()
    db = SessionLocal()
    
    try:
        # Create test users
        print("👤 Creating test users...")
        
        # Admin user
        admin_user = User(
            id=uuid.uuid4(),
            name="Admin User",
            email="admin@jobsearch.com",
            password_hash=get_password_hash("admin123"),
            role="admin",
            is_active=True
        )
        db.add(admin_user)
        db.flush()  # Flush to get the ID
        
        # Regular users
        users = []
        for i in range(1, 6):
            user = User(
                id=uuid.uuid4(),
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
        
        # Create sample job postings
        print("💼 Creating sample job postings...")
        
        sample_jobs = [
            {
                "title": "Senior Python Developer",
                "company": "TechCorp Inc",
                "location": "San Francisco, CA",
                "description": "We are looking for a senior Python developer with 5+ years of experience in web development, API design, and database management.",
                "requirements": "Python, Django, FastAPI, PostgreSQL, AWS, Docker, Kubernetes",
                "salary_min": 120000,
                "salary_max": 160000,
                "salary_currency": "USD",
                "job_type": "full-time",
                "remote": True,
                "source": "indeed",
                "source_id": f"indeed_{i}",
                "url": "https://indeed.com/viewjob?jk=123456",
                "skills_required": ["Python", "Django", "FastAPI", "PostgreSQL", "AWS", "Docker"],
                "experience_level": "senior",
                "is_active": True
            },
            {
                "title": "Frontend React Developer",
                "company": "StartupXYZ",
                "location": "New York, NY",
                "description": "Join our growing team as a React developer. We're building the next generation of web applications.",
                "requirements": "React, JavaScript, TypeScript, HTML, CSS, Git",
                "salary_min": 80000,
                "salary_max": 120000,
                "salary_currency": "USD",
                "job_type": "full-time",
                "remote": False,
                "source": "linkedin",
                "source_id": f"linkedin_{i}",
                "url": "https://linkedin.com/jobs/view/123456",
                "skills_required": ["React", "JavaScript", "TypeScript", "HTML", "CSS"],
                "experience_level": "mid",
                "is_active": True
            },
            {
                "title": "Data Scientist",
                "company": "DataCorp",
                "location": "Remote",
                "description": "We need a data scientist to help us build machine learning models and analyze large datasets.",
                "requirements": "Python, Machine Learning, Pandas, NumPy, Scikit-learn, TensorFlow",
                "salary_min": 100000,
                "salary_max": 140000,
                "salary_currency": "USD",
                "job_type": "full-time",
                "remote": True,
                "source": "glassdoor",
                "source_id": f"glassdoor_{i}",
                "url": "https://glassdoor.com/job-listing/123456",
                "skills_required": ["Python", "Machine Learning", "Pandas", "NumPy", "Scikit-learn"],
                "experience_level": "senior",
                "is_active": True
            },
            {
                "title": "DevOps Engineer",
                "company": "CloudTech",
                "location": "Austin, TX",
                "description": "Looking for a DevOps engineer to manage our cloud infrastructure and CI/CD pipelines.",
                "requirements": "AWS, Docker, Kubernetes, Jenkins, Terraform, Linux",
                "salary_min": 90000,
                "salary_max": 130000,
                "salary_currency": "USD",
                "job_type": "full-time",
                "remote": True,
                "source": "indeed",
                "source_id": f"indeed_{i+3}",
                "url": "https://indeed.com/viewjob?jk=789012",
                "skills_required": ["AWS", "Docker", "Kubernetes", "Jenkins", "Terraform"],
                "experience_level": "mid",
                "is_active": True
            },
            {
                "title": "Full Stack Developer",
                "company": "WebSolutions",
                "location": "Chicago, IL",
                "description": "Full stack developer needed for our e-commerce platform. Experience with both frontend and backend required.",
                "requirements": "JavaScript, Node.js, React, MongoDB, Express, Git",
                "salary_min": 70000,
                "salary_max": 110000,
                "salary_currency": "USD",
                "job_type": "full-time",
                "remote": False,
                "source": "linkedin",
                "source_id": f"linkedin_{i+4}",
                "url": "https://linkedin.com/jobs/view/789012",
                "skills_required": ["JavaScript", "Node.js", "React", "MongoDB", "Express"],
                "experience_level": "mid",
                "is_active": True
            }
        ]
        
        for i, job_data in enumerate(sample_jobs):
            job = JobPosting(
                id=uuid.uuid4(),
                **job_data,
                created_at=datetime.now() - timedelta(days=i),
                updated_at=datetime.now() - timedelta(days=i)
            )
            db.add(job)
            db.flush()  # Flush to get the ID
        
        db.commit()
        print(f"✅ Created {len(sample_jobs)} job postings")
        
        # Create sample resumes for users
        print("📄 Creating sample resumes...")
        
        sample_resume_data = {
            "skills": ["Python", "JavaScript", "React", "Node.js", "PostgreSQL", "AWS", "Docker"],
            "experience_years": 3,
            "education": ["Bachelor of Computer Science - University of Technology"],
            "previous_companies": ["TechStart Inc", "WebDev Solutions"],
            "certifications": ["AWS Certified Developer", "Google Cloud Professional"],
            "languages": ["English", "Spanish"],
            "summary": "Experienced full-stack developer with 3+ years of experience in web development and cloud technologies."
        }
        
        for user in users[:3]:  # Create resumes for first 3 users
            resume = Resume(
                id=uuid.uuid4(),
                user_id=user.id,
                filename=f"resume_{user.name.replace(' ', '_').lower()}.pdf",
                file_path=f"uploads/resumes/{user.id}/resume.pdf",
                file_size=1024000,  # 1MB
                parsed_data=json.dumps(sample_resume_data),
                created_at=datetime.now() - timedelta(days=5)
            )
            db.add(resume)
            db.flush()  # Flush to get the ID
        
        db.commit()
        print(f"✅ Created {len(users[:3])} sample resumes")
        
        # Create user preferences
        print("⚙️ Creating user preferences...")
        
        for user in users[:3]:
            preference = Preference(
                id=uuid.uuid4(),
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
            db.flush()  # Flush to get the ID
        
        db.commit()
        print(f"✅ Created {len(users[:3])} user preferences")
        
        # Create sample applications
        print("📝 Creating sample applications...")
        
        # Get some jobs for applications
        jobs = db.query(JobPosting).limit(3).all()
        
        for i, user in enumerate(users[:2]):  # Create applications for first 2 users
            if i < len(jobs):
                application = Application(
                    id=uuid.uuid4(),
                    user_id=user.id,
                    job_posting_id=jobs[i].id,
                    status="applied",
                    cover_letter=f"Dear Hiring Manager,\n\nI am very interested in the {jobs[i].title} position at {jobs[i].company}. With my experience in {', '.join(sample_resume_data['skills'][:3])}, I believe I would be a great fit for this role.\n\nBest regards,\n{user.name}",
                    auto_applied=False,
                    applied_at=datetime.now() - timedelta(days=2),
                    updated_at=datetime.now() - timedelta(days=2)
                )
                db.add(application)
                db.flush()  # Flush to get the ID
        
        db.commit()
        print(f"✅ Created sample applications")
        
        # Create sample notifications
        print("🔔 Creating sample notifications...")
        
        notification_templates = [
            {
                "title": "New Job Match Found!",
                "message": "We found a new job that matches your profile: Senior Python Developer at TechCorp Inc",
                "type": "job_match"
            },
            {
                "title": "Application Status Update",
                "message": "Your application for Frontend React Developer at StartupXYZ is now under review.",
                "type": "application_update"
            },
            {
                "title": "Welcome to Job Search!",
                "message": "Welcome to our AI-powered job search platform. Upload your resume to get started with personalized job recommendations.",
                "type": "system"
            }
        ]
        
        for user in users[:3]:
            for i, template in enumerate(notification_templates):
                notification = Notification(
                    id=uuid.uuid4(),
                    user_id=user.id,
                    title=template["title"],
                    message=template["message"],
                    type=template["type"],
                    is_read=i == 0,  # First notification is read
                    created_at=datetime.now() - timedelta(days=i+1)
                )
                db.add(notification)
                db.flush()  # Flush to get the ID
        
        db.commit()
        print(f"✅ Created sample notifications")
        
        print("\n🎉 Test data creation completed successfully!")
        print("\n📋 Test Accounts Created:")
        print("👤 Admin: admin@jobsearch.com / admin123")
        print("👤 User 1: user1@example.com / password123")
        print("👤 User 2: user2@example.com / password123")
        print("👤 User 3: user3@example.com / password123")
        print("👤 User 4: user4@example.com / password123")
        print("👤 User 5: user5@example.com / password123")
        
    except Exception as e:
        print(f"❌ Error creating test data: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    create_test_data()
