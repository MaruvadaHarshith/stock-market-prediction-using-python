"""
Stock Price Prediction - Development & Deployment Guide

This file contains step-by-step instructions for setting up and deploying
the Stock Price Prediction application.
"""

# ============================================================================
# 1. INITIAL SETUP
# ============================================================================

# Get your free Alpha Vantage API key:
# Visit: https://www.alphavantage.co/api/
# Copy your API key for use in the .env file

# Create Firebase project:
# 1. Go to https://firebase.google.com/
# 2. Create new project
# 3. Download service account JSON
# 4. Extract credentials for .env

# ============================================================================
# 2. ENVIRONMENT CONFIGURATION
# ============================================================================

# Copy the example environment file:
# cp .env.example .env

# Edit .env and fill in your credentials:
# - ALPHA_VANTAGE_API_KEY: Your stock data API key
# - Firebase credentials: From your Firebase project
# - LSTM settings can be kept as defaults

# ============================================================================
# 3. DOCKER DEPLOYMENT (RECOMMENDED)
# ============================================================================

# Build and start all services:
docker-compose up -d

# View logs:
docker-compose logs -f

# Stop services:
docker-compose down

# Access the application:
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/api/docs

# ============================================================================
# 4. MANUAL INSTALLATION (ALTERNATIVE)
# ============================================================================

# === BACKEND SETUP ===
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp ../.env.example ../.env
# Edit ../.env with your credentials

# Run backend development server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# For production use Gunicorn:
gunicorn -w 4 -b 0.0.0.0:8000 app.main:app

# === FRONTEND SETUP ===
cd frontend

# Install dependencies
npm install

# Development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# ============================================================================
# 5. TESTING THE APPLICATION
# ============================================================================

# Test Backend API:
curl http://localhost:8000/health

# Test a stock prediction:
curl -X GET "http://localhost:8000/api/stocks/price/AAPL"

# Test stock search:
curl "http://localhost:8000/api/stocks/search?keywords=Apple"

# View full API documentation:
# http://localhost:8000/api/docs  (Swagger UI)
# http://localhost:8000/api/redoc (ReDoc)

# ============================================================================
# 6. CLOUD DEPLOYMENT
# ============================================================================

# === AWS DEPLOYMENT ===

# 1. Build Docker images for ECR:
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin your_account_id.dkr.ecr.us-east-1.amazonaws.com

docker build -f backend/Dockerfile -t stock-prophet-backend .
docker tag stock-prophet-backend:latest your_account_id.dkr.ecr.us-east-1.amazonaws.com/stock-prophet-backend:latest
docker push your_account_id.dkr.ecr.us-east-1.amazonaws.com/stock-prophet-backend:latest

# 2. Deploy with ECS/Fargate or EKS (Kubernetes)

# === GOOGLE CLOUD DEPLOYMENT ===

# 1. Push to GCR:
docker tag stock-prophet-backend:latest gcr.io/your-project/stock-prophet-backend
docker push gcr.io/your-project/stock-prophet-backend

# 2. Deploy to Cloud Run or GKE

# === AZURE DEPLOYMENT ===

# 1. Push to ACR:
az acr login --name yourregistry
docker tag stock-prophet-backend:latest yourregistry.azurecr.io/stock-prophet-backend
docker push yourregistry.azurecr.io/stock-prophet-backend

# 2. Deploy to Azure Container Instances or AKS

# ============================================================================
# 7. KUBERNETES DEPLOYMENT
# ============================================================================

# Create namespace:
kubectl create namespace stock-prophet

# Create ConfigMap for environment variables:
kubectl create configmap stock-prophet-config --from-file=.env -n stock-prophet

# Deploy using Docker Compose to Kubernetes:
kompose -f docker-compose.yml -o k8s-manifests convert

# Apply manifests:
kubectl apply -f k8s-manifests/ -n stock-prophet

# Check deployment status:
kubectl get all -n stock-prophet

# View logs:
kubectl logs -f deployment/backend -n stock-prophet

# ============================================================================
# 8. MONITORING & MAINTENANCE
# ============================================================================

# Health checks:
# - Backend: http://localhost:8000/health
# - Frontend: http://localhost:3000

# View application logs:
docker-compose logs backend
docker-compose logs frontend

# Monitor resource usage:
docker stats

# Update dependencies:
pip list --outdated  # Backend
npm outdated         # Frontend

# Train LSTM model with fresh data:
curl -X POST "http://localhost:8000/api/predictions/train" \
  -H "Content-Type: application/json" \
  -d '{"symbol": "AAPL", "epochs": 50, "batch_size": 32}'

# ============================================================================
# 9. PRODUCTION CHECKLIST
# ============================================================================

# Before deploying to production:

# [ ] Set ENVIRONMENT=production in .env
# [ ] Set DEBUG=False
# [ ] Configure proper CORS origins
# [ ] Set up Firebase security rules
# [ ] Configure API rate limiting
# [ ] Set up monitoring and alerting
# [ ] Configure backup strategy
# [ ] Set up SSL/TLS certificates
# [ ] Enable API authentication if needed
# [ ] Configure auto-scaling policies
# [ ] Set up CDN for frontend assets
# [ ] Configure WAF (Web Application Firewall)
# [ ] Set up comprehensive logging
# [ ] Plan database backup schedule
# [ ] Document runbooks
# [ ] Set up incident response procedures

# ============================================================================
# 10. TROUBLESHOOTING
# ============================================================================

# API returns 429 (Too Many Requests):
# - Alpha Vantage free tier: 5 requests per minute
# - Implement request queuing or upgrade API tier

# LSTM prediction taking too long:
# - Model prediction typically takes 1-5 seconds
# - Increase timeout in API calls
# - Consider caching predictions

# Frontend not connecting to backend:
# - Check VUE_APP_API_URL in frontend environment
# - Verify CORS configuration in backend
# - Check firewall and network connectivity

# Firebase connection failing:
# - Verify credentials in .env file
# - Check Firebase project is active
# - Verify firestore database is created
# - Check network connectivity to Firebase

# Out of memory errors:
# - Reduce LSTM_BATCH_SIZE in config
# - Limit historical data fetched
# - Use smaller models

# ============================================================================
# 11. PERFORMANCE OPTIMIZATION
# ============================================================================

# Frontend:
# - Build is optimized with Vite
# - Enable gzip compression
# - Use CDN for static assets
# - Implement lazy loading for charts

# Backend:
# - Model predictions are cached (TTL configurable)
# - API responses use gzip compression
# - Connection pooling for databases
# - Async background tasks for heavy operations

# Database:
# - Firebase auto-scaling handles load
# - Index important queries
# - Archive old data periodically

# ============================================================================
# 12. SECURITY
# ============================================================================

# IMPORTANT SECURITY MEASURES:

# [ ] Never commit .env with real credentials
# [ ] Use environment variables for all secrets
# [ ] Enable Firebase security rules
# [ ] Implement API authentication/authorization
# [ ] Use HTTPS in production
# [ ] Set secure headers (CORS, CSP, etc.)
# [ ] Validate and sanitize all inputs
# [ ] Enable request logging and monitoring
# [ ] Regular security audits
# [ ] Keep dependencies updated
# [ ] Implement rate limiting
# [ ] Use secrets manager for credentials

# ============================================================================
# DEPLOYMENT SUMMARY
# ============================================================================

# The application is ready for production deployment!
# 
# Technology: Docker, FastAPI, Vue.js 3, TensorFlow
# Scalability: Horizontal scaling with Kubernetes
# Monitoring: Health checks, comprehensive logging
# Documentation: Full API docs at /api/docs
#
# This is a production-grade full-stack application suitable for:
# - Cloud deployment (AWS, GCP, Azure)
# - Kubernetes orchestration
# - Portfolio demonstration
# - Resume building
#
# Good luck with your deployment! 🚀
