#!/usr/bin/env python3
"""
Fix database permissions error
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
    print("🔧 Fixing Database Permissions Error")
    print("=" * 50)
    
    print("The error 'permission denied for schema public' means your database user doesn't have the right permissions.")
    print("\nHere are the solutions:")
    
    print("\n🚀 **SOLUTION 1: Use Docker (Recommended)**")
    print("This is the easiest way to avoid permission issues:")
    print("```bash")
    print("# Start PostgreSQL with Docker")
    print("docker-compose up -d postgres")
    print("")
    print("# Wait a moment for PostgreSQL to start")
    print("sleep 10")
    print("")
    print("# Run migrations")
    print("alembic upgrade head")
    print("")
    print("# Start the backend")
    print("uvicorn app.main:app --reload")
    print("```")
    
    print("\n🔧 **SOLUTION 2: Fix PostgreSQL Permissions**")
    print("If you want to use your local PostgreSQL:")
    print("```bash")
    print("# Connect to PostgreSQL as superuser")
    print("psql -U postgres")
    print("")
    print("# Grant permissions to your user")
    print("GRANT ALL PRIVILEGES ON DATABASE jobsearch TO your_username;")
    print("GRANT ALL PRIVILEGES ON SCHEMA public TO your_username;")
    print("GRANT CREATE ON SCHEMA public TO your_username;")
    print("")
    print("# Exit psql")
    print("\\q")
    print("```")
    
    print("\n💡 **SOLUTION 3: Use SQLite (Quick Test)**")
    print("For quick testing without PostgreSQL setup:")
    print("```bash")
    print("# Update .env file to use SQLite")
    print("echo 'DATABASE_URL=sqlite:///./jobsearch.db' > .env")
    print("")
    print("# Run migrations")
    print("alembic upgrade head")
    print("")
    print("# Start the backend")
    print("uvicorn app.main:app --reload")
    print("```")
    
    print("\n🔍 **SOLUTION 4: Create New Database User**")
    print("Create a new user with proper permissions:")
    print("```bash")
    print("# Connect as postgres superuser")
    print("psql -U postgres")
    print("")
    print("# Create new user")
    print("CREATE USER jobsearch_user WITH PASSWORD 'your_password';")
    print("")
    print("# Create database")
    print("CREATE DATABASE jobsearch OWNER jobsearch_user;")
    print("")
    print("# Grant all privileges")
    print("GRANT ALL PRIVILEGES ON DATABASE jobsearch TO jobsearch_user;")
    print("")
    print("# Exit and update .env")
    print("\\q")
    print("")
    print("# Update .env file")
    print("echo 'DATABASE_URL=postgresql://jobsearch_user:your_password@localhost:5432/jobsearch' > .env")
    print("```")
    
    print("\n📝 **Current .env file content:**")
    if Path(".env").exists():
        with open(".env", "r") as f:
            content = f.read()
            print(content)
    else:
        print("No .env file found")
    
    print("\n🎯 **Recommended Next Steps:**")
    print("1. Try Solution 1 (Docker) - it's the easiest")
    print("2. If Docker doesn't work, try Solution 3 (SQLite) for quick testing")
    print("3. For production, use Solution 2 or 4 to fix PostgreSQL permissions")

if __name__ == "__main__":
    main()
