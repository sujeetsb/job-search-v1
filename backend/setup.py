#!/usr/bin/env python3
"""
Setup script for the AI-Powered Job Search backend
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
    """Main setup function"""
    print("🚀 Setting up AI-Powered Job Search Backend")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("requirements.txt").exists():
        print("❌ requirements.txt not found. Please run this script from the backend directory.")
        sys.exit(1)
    
    # Install dependencies
    if not run_command("pip install -r requirements.txt", "Installing Python dependencies"):
        print("❌ Failed to install dependencies. Please check your Python environment.")
        sys.exit(1)
    
    # Create .env file if it doesn't exist
    if not Path(".env").exists():
        print("📝 Creating .env file from template...")
        if Path("env.template").exists():
            run_command("cp env.template .env", "Copying environment template")
            print("⚠️  Please edit .env file with your database credentials before running migrations.")
        else:
            print("⚠️  env.template not found. Please create .env file manually.")
    
    # Check if database is accessible
    print("🔍 Checking database connection...")
    try:
        from app.core.config import settings
        from sqlalchemy import create_engine
        engine = create_engine(settings.DATABASE_URL)
        with engine.connect() as conn:
            print("✅ Database connection successful")
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        print("Please check your database configuration in .env file")
        return
    
    # Initialize Alembic if not already done
    if not Path("alembic/versions").exists():
        print("📁 Alembic directory structure already exists")
    else:
        print("📁 Alembic is already initialized")
    
    # Create initial migration
    print("🔄 Creating initial migration...")
    if run_command("alembic revision --autogenerate -m 'Initial migration'", "Creating initial migration"):
        print("✅ Initial migration created successfully")
        
        # Run migrations
        if run_command("alembic upgrade head", "Running database migrations"):
            print("✅ Database migrations completed successfully")
            print("\n🎉 Setup completed successfully!")
            print("\nNext steps:")
            print("1. Start the backend server: uvicorn app.main:app --reload")
            print("2. Start the frontend: cd ../frontend && npm run dev")
            print("3. Access the API docs at: http://localhost:8000/docs")
        else:
            print("❌ Failed to run migrations")
    else:
        print("❌ Failed to create initial migration")

if __name__ == "__main__":
    main()
