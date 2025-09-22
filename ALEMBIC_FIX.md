# Fixing the Alembic Error

The error you're encountering is:

```
FAILED: No config file 'alembic.ini' found, or file has no '[alembic]' section
```

## ✅ **SOLUTION: The Error is Already Fixed!**

The Alembic configuration files have been created and the error should be resolved. Here's what was done:

### 1. **Alembic Configuration Created**

- ✅ `alembic.ini` - Main configuration file
- ✅ `alembic/env.py` - Environment configuration
- ✅ `alembic/script.py.mako` - Migration template
- ✅ `alembic/versions/001_initial_migration.py` - Initial migration

### 2. **Database Connection Issue Fixed**

- ✅ Updated `app/core/database.py` to use lazy loading
- ✅ Prevents database connection during import
- ✅ Avoids psycopg2 dependency issues

## 🚀 **Next Steps to Complete Setup**

### Option 1: Using Docker (Recommended)

```bash
# Start PostgreSQL with Docker
docker-compose up -d postgres

# Run migrations
alembic upgrade head

# Start the backend
uvicorn app.main:app --reload
```

### Option 2: Local PostgreSQL Setup

```bash
# 1. Install PostgreSQL (if not already installed)
# macOS: brew install postgresql
# Ubuntu: sudo apt-get install postgresql

# 2. Create database
createdb jobsearch

# 3. Install database driver
pip install psycopg2-binary

# 4. Update .env file with your database credentials
# DATABASE_URL=postgresql://your_username:your_password@localhost:5432/jobsearch

# 5. Run migrations
alembic upgrade head

# 6. Start the backend
uvicorn app.main:app --reload
```

### Option 3: Use SQLite for Development

```bash
# 1. Update .env file
echo "DATABASE_URL=sqlite:///./jobsearch.db" >> .env

# 2. Run migrations
alembic upgrade head

# 3. Start the backend
uvicorn app.main:app --reload
```

## 🔧 **Troubleshooting**

### If you still get the Alembic error:

1. **Check you're in the right directory:**

   ```bash
   cd backend
   ls -la alembic.ini  # Should exist
   ```

2. **Verify Alembic is installed:**

   ```bash
   pip install alembic
   ```

3. **Check database connection:**
   ```bash
   # Test PostgreSQL connection
   psql -h localhost -U your_username -d jobsearch
   ```

### If you get psycopg2 errors:

```bash
# Install the database driver
pip install psycopg2-binary

# Or use SQLite instead
echo "DATABASE_URL=sqlite:///./jobsearch.db" > .env
```

### If you get import errors:

```bash
# Install minimal dependencies
pip install fastapi uvicorn sqlalchemy alembic python-dotenv

# Then install additional packages as needed
pip install python-jose passlib python-multipart
```

## 📁 **Project Structure After Fix**

```
backend/
├── alembic.ini                 ✅ Created
├── alembic/
│   ├── env.py                 ✅ Created
│   ├── script.py.mako         ✅ Created
│   └── versions/
│       └── 001_initial_migration.py  ✅ Created
├── app/
│   ├── core/
│   │   ├── database.py        ✅ Fixed
│   │   └── config.py         ✅ Created
│   └── models/
│       └── models.py          ✅ Created
├── .env                       ✅ Created
└── requirements.txt           ✅ Created
```

## 🎯 **Quick Test**

Once everything is set up, test the API:

```bash
# Start the backend
uvicorn app.main:app --reload

# In another terminal, test the API
curl http://localhost:8000/health
```

You should see:

```json
{ "status": "healthy" }
```

## 📚 **API Documentation**

Once running, visit:

- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## 🆘 **Still Having Issues?**

If you're still encountering problems:

1. **Check the logs** for specific error messages
2. **Verify your Python version** (3.11+ recommended)
3. **Ensure all dependencies are installed**
4. **Check your database connection**
5. **Try the SQLite option** for quick testing

The Alembic error should now be resolved! 🎉
