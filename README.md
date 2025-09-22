# AI-Powered Job Search & Auto Apply Web Application

A comprehensive job search platform with AI-powered resume parsing, automated job applications, and role-based access control.

## 🚀 Features

- **Resume Parser**: AI-powered extraction of skills and experience
- **Job Fetcher**: Automated job posting retrieval from multiple sources
- **Auto Apply**: Automated job application with Selenium/Playwright
- **Notifications**: Email alerts for job matches and application status
- **RBAC**: Role-based access control for users and admins
- **Dashboard**: User and admin dashboards with comprehensive job management

## 🛠 Tech Stack

- **Backend**: Python FastAPI
- **Frontend**: Next.js with TailwindCSS
- **Database**: PostgreSQL
- **Authentication**: JWT with NextAuth
- **Automation**: Selenium/Playwright
- **Notifications**: SMTP/SendGrid
- **Deployment**: Docker + GitHub Actions

## 📁 Project Structure

```
Job Search 2/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── core/           # Core functionality
│   │   ├── models/         # Database models
│   │   ├── services/       # Business logic
│   │   └── tools/          # AI tools (resume parser, job fetcher, etc.)
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/               # Next.js frontend
│   ├── components/         # React components
│   ├── pages/             # Next.js pages
│   ├── styles/            # TailwindCSS styles
│   └── package.json
├── docker-compose.yml
├── .github/workflows/      # CI/CD pipeline
└── README.md
```

## 🚀 Quick Start

1. **Clone and setup**:

   ```bash
   git clone <repository>
   cd "Job Search 2"
   ```

2. **Backend setup**:

   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

3. **Frontend setup**:

   ```bash
   cd frontend
   npm install
   npm run dev
   ```

4. **Database setup**:
   ```bash
   docker-compose up -d postgres
   ```

## 🔐 Authentication & RBAC

- **User Role**: Can upload resumes, search jobs, apply to jobs
- **Admin Role**: Can manage users, jobs, and system settings
- **JWT Authentication**: Secure token-based authentication
- **Protected Routes**: Role-based route protection

## 📊 Database Schema

- **Users**: User management with roles
- **Resumes**: Resume storage and parsing results
- **JobPostings**: Job listings from various sources
- **Applications**: Job application tracking
- **Notifications**: User notification system
- **Preferences**: User job search preferences

## 🔧 API Endpoints

### Authentication

- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `GET /auth/me` - Get user profile

### Resume Management

- `POST /resume/upload` - Upload resume
- `GET /resume/{user_id}` - Get user resume

### Job Management

- `GET /jobs/recommended` - Get recommended jobs
- `GET /jobs/search` - Search jobs
- `POST /admin/jobs/fetch` - Fetch new jobs (Admin)

### Applications

- `POST /applications/apply` - Apply to job
- `GET /applications/{user_id}` - Get user applications

## 🎯 AI Tools

1. **Resume Parser**: Extracts skills, experience, and preferences
2. **Job Fetcher**: Retrieves jobs from multiple APIs
3. **Auto Applier**: Automated job application submission
4. **Notification System**: Email alerts and status updates

## 🚀 Deployment

- **Docker**: Containerized deployment
- **CI/CD**: GitHub Actions pipeline
- **Database**: PostgreSQL with migrations
- **Monitoring**: Application health checks

## 📝 License

MIT License - see LICENSE file for details
