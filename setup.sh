#!/bin/bash

# Stock Prophet - Setup and Launch Script
# This script automates the setup process

set -e

echo "======================================"
echo "Stock Prophet Setup & Launch"
echo "======================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo -e "${RED}Docker is not installed. Please install Docker and try again.${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Docker found${NC}"

# Check if .env exists
if [ ! -f .env ]; then
    echo -e "${YELLOW}Creating .env file from template...${NC}"
    cp .env.example .env
    echo -e "${YELLOW}Please edit .env with your API keys (Alpha Vantage, Firebase)${NC}"
    echo -e "${YELLOW}Then run this script again.${NC}"
    exit 1
fi

echo -e "${GREEN}✓ .env file found${NC}"

# Check if API key is configured
if grep -q "your_api_key_here" .env; then
    echo -e "${RED}Please configure your API keys in .env file first!${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Configuration looks good${NC}"

# Start services
echo -e "\n${GREEN}Starting services with Docker Compose...${NC}"
docker-compose up -d

# Wait for services to be healthy
echo -e "\n${YELLOW}Waiting for services to be ready...${NC}"
sleep 5

# Check if backend is healthy
for i in {1..30}; do
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Backend is running${NC}"
        break
    fi
    if [ $i -eq 30 ]; then
        echo -e "${RED}Backend failed to start${NC}"
        exit 1
    fi
    echo "Waiting for backend... ($i/30)"
    sleep 1
done

# Check if frontend is running
for i in {1..30}; do
    if curl -f http://localhost:3000 > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Frontend is running${NC}"
        break
    fi
    if [ $i -eq 30 ]; then
        echo -e "${RED}Frontend failed to start${NC}"
        exit 1
    fi
    echo "Waiting for frontend... ($i/30)"
    sleep 1
done

echo -e "\n${GREEN}=====================================${NC}"
echo -e "${GREEN}✓ Setup Complete!${NC}"
echo -e "${GREEN}=====================================${NC}"
echo ""
echo -e "Frontend URL: ${YELLOW}http://localhost:3000${NC}"
echo -e "Backend API: ${YELLOW}http://localhost:8000${NC}"
echo -e "API Docs: ${YELLOW}http://localhost:8000/api/docs${NC}"
echo ""
echo "To stop the services, run: docker-compose down"
echo ""
