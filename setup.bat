#!/bin/bash

# Windows Setup Script (for use with Git Bash or WSL)
# Stock Prophet - Setup and Launch

set -e

echo "======================================"
echo "Stock Prophet Setup (Windows)"
echo "======================================"

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env from template..."
    copy .env.example .env
    echo "Please edit .env with your API keys"
    exit 1
fi

# Start Docker Compose
echo "Starting services..."
docker-compose up -d

REM Check services
timeout /t 5
echo "Waiting for services to start..."

REM Test backend
:retry_backend
timeout /t 1
curl http://localhost:8000/health >nul 2>&1
if errorlevel 1 goto retry_backend

echo "Frontend: http://localhost:3000"
echo "API: http://localhost:8000"
echo "Docs: http://localhost:8000/api/docs"
