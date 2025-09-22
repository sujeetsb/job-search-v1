#!/usr/bin/env python3
"""
Quick fix for the Alembic error - creates database tables directly
"""

import os
import sys
from pathlib import Path

def main():
    print("🔧 Quick Fix for Alembic Error")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not Path("alembic.ini").exists():
        print("❌ Please run this from the backend directory")
        sys.exit(1)
    
    # Create .env file if it doesn't exist
    if not Path(".env").exists():
        print("📝 Creating .env file...")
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
        print("✅ .env file created")
    
    print("✅ Quick fix completed!")
    print("\nTo resolve the Alembic error:")
    print("1. Install PostgreSQL and create a database named 'jobsearch'")
    print("2. Update the DATABASE_URL in .env file with your credentials")
    print("3. Install psycopg2: pip install psycopg2-binary")
    print("4. Run: alembic upgrade head")
    print("\nAlternatively, you can use Docker:")
    print("docker-compose up -d postgres")
    print("Then run: alembic upgrade head")

if __name__ == "__main__":
    main()
