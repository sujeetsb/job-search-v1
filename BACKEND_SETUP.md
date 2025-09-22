# Backend Setup Guide

This guide will help you set up the FastAPI backend for the AI-Powered Job Search application.

## Prerequisites

- Python 3.11+
- PostgreSQL database
- pip (Python package manager)

## Quick Setup

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

```bash
# Copy the environment template
cp env.template .env

# Edit the .env file with your database credentials
nano .env  # or use your preferred editor
```

**Important**: Update the following in your `.env` file:

- `DATABASE_URL`: Your PostgreSQL connection string
- `SECRET_KEY`: A secure secret key for JWT tokens
- Other API keys as needed

### 3. Set Up Database

#### Option A: Using Docker (Recommended)

```bash
# Start PostgreSQL with Docker
docker run --name jobsearch-postgres \
  -e POSTGRES_DB=jobsearch \
  -e POSTGRES_USER=user \
  -e POSTGRES_PASSWORD=password \
  -p 5432:5432 \
  -d postgres:15
```

#### Option B: Local PostgreSQL

```bash
# Create database
createdb jobsearch

# Or using psql
psql -U postgres
CREATE DATABASE jobsearch;
CREATE USER jobsearch_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE jobsearch TO jobsearch_user;
```

### 4. Run Database Migrations

```bash
# Initialize Alembic (if not already done)
alembic init alembic

# Create initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

### 5. Start the Backend Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

- **API**: http://localhost:8000
- **Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## Troubleshooting

### Common Issues

#### 1. Alembic Configuration Error

```
FAILED: No config file 'alembic.ini' found
```

**Solution**: The `alembic.ini` file is already created in the project. Make sure you're in the backend directory:

```bash
cd backend
alembic upgrade head
```

#### 2. Database Connection Error

```
ModuleNotFoundError: No module named 'psycopg2'
```

**Solution**: Install the required database driver:

```bash
pip install psycopg2-binary
```

#### 3. Import Errors

```
ModuleNotFoundError: No module named 'app'
```

**Solution**: Make sure you're in the backend directory and have installed all dependencies:

```bash
cd backend
pip install -r requirements.txt
```

#### 4. Database URL Issues

```
sqlalchemy.exc.OperationalError: could not connect to server
```

**Solution**: Check your database configuration:

1. Ensure PostgreSQL is running
2. Verify the `DATABASE_URL` in your `.env` file
3. Check if the database exists
4. Verify user permissions

### Manual Setup Steps

If the automated setup doesn't work, follow these manual steps:

#### 1. Install Dependencies

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary alembic
pip install python-jose[cryptography] passlib[bcrypt] python-multipart
pip install pydantic pydantic-settings python-dotenv
pip install httpx selenium playwright beautifulsoup4 requests
pip install pandas numpy scikit-learn spacy nltk
pip install python-docx PyPDF2 sendgrid celery redis
```

#### 2. Initialize Alembic

```bash
alembic init alembic
```

#### 3. Configure Alembic

Update `alembic/env.py` to import your models:

```python
from app.models.models import *
target_metadata = Base.metadata
```

#### 4. Create Migration

```bash
alembic revision --autogenerate -m "Initial migration"
```

#### 5. Apply Migration

```bash
alembic upgrade head
```

## Development

### Running in Development Mode

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Running Background Tasks

```bash
# Start Celery worker
celery -A app.core.celery worker --loglevel=info

# Start Celery beat (scheduler)
celery -A app.core.celery beat --loglevel=info
```

### Testing

```bash
# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```

## Production Deployment

### Using Docker

```bash
# Build image
docker build -t jobsearch-backend .

# Run container
docker run -p 8000:8000 --env-file .env jobsearch-backend
```

### Using Docker Compose

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f backend
```

## Environment Variables Reference

| Variable                      | Description                  | Default                                               |
| ----------------------------- | ---------------------------- | ----------------------------------------------------- |
| `DATABASE_URL`                | PostgreSQL connection string | `postgresql://user:password@localhost:5432/jobsearch` |
| `SECRET_KEY`                  | JWT secret key               | `your-secret-key-change-in-production`                |
| `ALGORITHM`                   | JWT algorithm                | `HS256`                                               |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time        | `30`                                                  |
| `ALLOWED_HOSTS`               | CORS allowed hosts           | `["http://localhost:3000", "http://localhost:8000"]`  |
| `SMTP_HOST`                   | SMTP server host             | `smtp.gmail.com`                                      |
| `SMTP_PORT`                   | SMTP server port             | `587`                                                 |
| `SMTP_USER`                   | SMTP username                | -                                                     |
| `SMTP_PASSWORD`               | SMTP password                | -                                                     |
| `SENDGRID_API_KEY`            | SendGrid API key             | -                                                     |
| `REDIS_URL`                   | Redis connection string      | `redis://localhost:6379`                              |
| `MAX_FILE_SIZE`               | Maximum file upload size     | `10485760` (10MB)                                     |
| `ALLOWED_FILE_TYPES`          | Allowed file extensions      | `[".pdf", ".doc", ".docx"]`                           |

## API Endpoints

Once the server is running, you can access:

- **OpenAPI Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

### Key Endpoints

- `POST /api/v1/auth/register` - User registration
- `POST /api/v1/auth/login` - User login
- `GET /api/v1/auth/me` - Get current user
- `POST /api/v1/resume/upload` - Upload resume
- `GET /api/v1/jobs/recommended` - Get recommended jobs
- `POST /api/v1/applications/apply` - Apply to job

## Support

If you encounter issues:

1. Check the logs for error messages
2. Verify all environment variables are set correctly
3. Ensure the database is running and accessible
4. Check that all dependencies are installed
5. Review the API documentation at http://localhost:8000/docs

For additional help, refer to the main README.md file or create an issue in the project repository.
