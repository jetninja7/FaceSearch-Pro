@echo off
REM FaceSearch Pro - Local Development Setup for Windows
REM This script sets up the development environment on Windows

setlocal enabledelayedexpansion

echo.
echo ===========================================
echo FaceSearch Pro - Windows Development Setup
echo ===========================================
echo.

REM Check for Docker
echo Checking prerequisites...
docker --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker is not installed or not in PATH
    echo Please install Docker from https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)
echo [OK] Docker found

REM Check for Docker Compose
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker Compose is not installed or not in PATH
    echo Please install Docker Compose from https://docs.docker.com/compose/install/
    pause
    exit /b 1
)
echo [OK] Docker Compose found

REM Check for Git
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed or not in PATH
    echo Please install Git from https://git-scm.com/
    pause
    exit /b 1
)
echo [OK] Git found

echo.
echo Setting up environment...

REM Create .env.local if it doesn't exist
if not exist .env.local (
    if exist .env.example (
        copy .env.example .env.local
        echo [OK] Created .env.local from template
        echo NOTE: Please update .env.local with your settings
    )
) else (
    echo [INFO] .env.local already exists
)

echo.
echo Building Docker images...
docker-compose build
if errorlevel 1 (
    echo ERROR: Docker build failed
    pause
    exit /b 1
)

echo.
echo Starting services...
docker-compose up -d
if errorlevel 1 (
    echo ERROR: Failed to start services
    docker-compose logs
    pause
    exit /b 1
)

echo [OK] Services started

echo.
echo Waiting for services to be ready...
timeout /t 10 /nobreak

echo.
echo Checking service health...

for %%S in (postgres redis qdrant backend frontend) do (
    docker-compose ps %%S | find "Up" >nul
    if errorlevel 0 (
        echo [OK] %%S is running
    ) else (
        echo [WARN] %%S may not be running
    )
)

echo.
echo Applying database migrations...
docker-compose exec -T backend python -m alembic upgrade head
if errorlevel 1 (
    echo WARNING: Database migration may have failed
    echo Please check logs: docker-compose logs backend
)

echo.
echo Creating admin user...
docker-compose exec -T backend python -m app.scripts.create_admin ^
    --email admin@example.com ^
    --password admin123 >nul 2>&1

echo.
echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo Services are running at:
echo   Frontend:  http://localhost:3000
echo   Backend:   http://localhost:8000
echo   API Docs:  http://localhost:8000/docs
echo   Grafana:   http://localhost:3001 ^(admin/admin^)
echo.
echo Next steps:
echo   1. Open http://localhost:3000 in your browser
echo   2. Login with admin@example.com / admin123
echo   3. Start developing!
echo.
echo Useful commands:
echo   docker-compose logs -f backend     - View backend logs
echo   docker-compose logs -f frontend    - View frontend logs
echo   docker-compose down                - Stop all services
echo   docker-compose up -d               - Start all services again
echo.
echo Troubleshooting:
echo   - If ports are in use, edit docker-compose.yml
echo   - If build fails, run: docker-compose build --no-cache
echo   - Check logs: docker-compose logs
echo.
echo Documentation:
echo   - Architecture:  See ARCHITECTURE.md
echo   - API Docs:      See docs/API.md
echo   - Deployment:    See docs/DEPLOYMENT.md
echo   - Quick Ref:     See QUICK_REFERENCE.md
echo.
pause
