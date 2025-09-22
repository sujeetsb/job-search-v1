#!/usr/bin/env python3
"""
Simple script to fix the Alembic error and set up the database
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        return False

def main():
    """Main fix function"""
    print("🔧 Fixing Alembic Error for AI-Powered Job Search")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not Path("alembic.ini").exists():
        print("❌ alembic.ini not found. Please run this script from the backend directory.")
        sys.exit(1)
    
    # Create .env file if it doesn't exist
    if not Path(".env").exists():
        print("📝 Creating .env file from template...")
        if Path("env.template").exists():
            run_command("cp env.template .env", "Copying environment template")
            print("⚠️  Please edit .env file with your database credentials.")
        else:
            print("⚠️  env.template not found. Creating basic .env file...")
            with open(".env", "w") as f:
                f.write("""# Database Configuration
DATABASE_URL=postgresql://user:password@localhost:5432/jobsearch

# Security
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
ALLOWED_HOSTS=["http://localhost:3000", "http://localhost:8000"]

# Redis
REDIS_URL=redis://localhost:6379
""")
            print("✅ Basic .env file created")
    
    # Install minimal dependencies
    print("📦 Installing minimal dependencies...")
    if run_command("pip install fastapi uvicorn sqlalchemy alembic python-dotenv", "Installing core dependencies"):
        print("✅ Core dependencies installed")
    else:
        print("⚠️  Some dependencies failed to install, but continuing...")
    
    # Check if database is accessible (optional)
    print("🔍 Checking if database is accessible...")
    try:
        from sqlalchemy import create_engine
        from app.core.config import settings
        
        # Try to connect to database
        engine = create_engine(settings.DATABASE_URL)
        with engine.connect() as conn:
            print("✅ Database connection successful")
    except Exception as e:
        print(f"⚠️  Database connection failed: {e}")
        print("Please ensure PostgreSQL is running and update DATABASE_URL in .env file")
        print("You can continue with the setup and fix the database connection later.")
    
    # Run the migration
    print("🔄 Running database migration...")
    if run_command("alembic upgrade head", "Running database migrations"):
        print("✅ Database migrations completed successfully")
        print("\n🎉 Alembic error fixed!")
        print("\nNext steps:")
        print("1. Start the backend server: uvicorn app.main:app --reload")
        print("2. Access the API docs at: http://localhost:8000/docs")
        print("3. If you get import errors, install more dependencies as needed")
    else:
        print("❌ Migration failed. Please check your database configuration.")
        print("Make sure PostgreSQL is running and the DATABASE_URL is correct in .env file")

if __name__ == "__main__":
    main()
