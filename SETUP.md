# AI-Powered Job Search - Setup Guide

This guide will help you set up and run the AI-Powered Job Search application locally.

## Prerequisites

- Docker and Docker Compose
- Node.js 18+ (for local development)
- Python 3.11+ (for local development)
- PostgreSQL (if running without Docker)

## Quick Start with Docker

1. **Clone the repository**:

   ```bash
   git clone <repository-url>
   cd "Job Search 2"
   ```

2. **Set up environment variables**:

   ```bash
   cp backend/env.example backend/.env
   # Edit backend/.env with your configuration
   ```

3. **Start the application**:

   ```bash
   docker-compose up -d
   ```

4. **Access the application**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Local Development Setup

### Backend Setup

1. **Navigate to backend directory**:

   ```bash
   cd backend
   ```

2. **Create virtual environment**:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:

   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

5. **Set up database**:

   ```bash
   # Install PostgreSQL and create database
   createdb jobsearch

   # Run migrations (if using Alembic)
   alembic upgrade head
   ```

6. **Start the backend**:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Setup

1. **Navigate to frontend directory**:

   ```bash
   cd frontend
   ```

2. **Install dependencies**:

   ```bash
   npm install
   ```

3. **Set up environment variables**:

   ```bash
   cp .env.example .env.local
   # Edit .env.local with your configuration
   ```

4. **Start the frontend**:
   ```bash
   npm run dev
   ```

## Configuration

### Environment Variables

#### Backend (.env)

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/jobsearch

# Security
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Email Configuration
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# SendGrid (Alternative)
SENDGRID_API_KEY=your-sendgrid-api-key

# Job APIs
INDEED_API_KEY=your-indeed-api-key
LINKEDIN_API_KEY=your-linkedin-api-key
GLASSDOOR_API_KEY=your-glassdoor-api-key

# Redis
REDIS_URL=redis://localhost:6379

# AI/ML
OPENAI_API_KEY=your-openai-api-key
```

#### Frontend (.env.local)

```env
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-secret-key
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Database Setup

### Using Docker (Recommended)

```bash
docker-compose up -d postgres
```

### Manual PostgreSQL Setup

1. Install PostgreSQL
2. Create database:
   ```sql
   CREATE DATABASE jobsearch;
   CREATE USER jobsearch_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE jobsearch TO jobsearch_user;
   ```

## Running Background Tasks

### Using Docker Compose

```bash
docker-compose up -d celery celery-beat
```

### Local Development

```bash
# Start Celery worker
celery -A app.core.celery worker --loglevel=info

# Start Celery beat (scheduler)
celery -A app.core.celery beat --loglevel=info
```

## API Documentation

Once the backend is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Testing

### Backend Tests

```bash
cd backend
pytest tests/ -v
```

### Frontend Tests

```bash
cd frontend
npm test
```

### End-to-End Tests

```bash
# Run with Docker
docker-compose -f docker-compose.test.yml up --abort-on-container-exit
```

## Deployment

### Using Docker

```bash
# Build images
docker-compose build

# Deploy to production
docker-compose -f docker-compose.prod.yml up -d
```

### Manual Deployment

1. Set up production database
2. Configure environment variables
3. Run migrations
4. Start services with process manager (PM2, systemd, etc.)

## Monitoring and Logs

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Health Checks

- Backend: http://localhost:8000/health
- Frontend: http://localhost:3000

## Troubleshooting

### Common Issues

1. **Database Connection Error**:

   - Check if PostgreSQL is running
   - Verify DATABASE_URL in .env
   - Ensure database exists

2. **Port Already in Use**:

   - Change ports in docker-compose.yml
   - Kill existing processes using the ports

3. **Permission Errors**:

   - Check file permissions for uploads directory
   - Ensure Docker has proper permissions

4. **Email Not Sending**:
   - Verify SMTP credentials
   - Check firewall settings
   - Test with SendGrid instead

### Debug Mode

Enable debug logging:

```bash
# Backend
export LOG_LEVEL=DEBUG
uvicorn app.main:app --reload --log-level debug

# Frontend
npm run dev -- --debug
```

## Production Considerations

1. **Security**:

   - Change default SECRET_KEY
   - Use HTTPS
   - Configure CORS properly
   - Set up rate limiting

2. **Performance**:

   - Use Redis for caching
   - Configure database connection pooling
   - Set up CDN for static files

3. **Monitoring**:

   - Set up application monitoring
   - Configure log aggregation
   - Set up health checks

4. **Backup**:
   - Regular database backups
   - File storage backups
   - Configuration backups

## Support

For issues and questions:

- Check the logs first
- Review the API documentation
- Check GitHub issues
- Contact the development team
