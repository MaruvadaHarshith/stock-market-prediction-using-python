# Stock Price Prediction Application

A production-grade AI-powered application for predicting stock prices using LSTM neural networks.

## 🚀 Features

- **AI-Powered Predictions**: Advanced LSTM neural networks trained on historical stock data
- **Real-Time Data**: Integration with Alpha Vantage API for live market data
- **Technical Analysis**: Comprehensive indicators (SMA, EMA, RSI, MACD, Volatility)
- **Beautiful UI**: Modern, responsive Vue.js frontend with dark mode support
- **Firebase Integration**: Secure cloud database for predictions and watchlists
- **Production Ready**: Docker containerization, comprehensive error handling, API documentation
- **Resume-Friendly**: Professional-grade codebase suitable for portfolio demonstration

## 📋 Tech Stack

### Frontend
- **Vue.js 3** - Progressive JavaScript framework
- **Vite** - Lightning-fast frontend build tool
- **Chart.js** - Beautiful data visualization
- **Responsive Design** - Works on all devices

### Backend
- **FastAPI** - Modern, fast Python web framework
- **TensorFlow/Keras** - Deep learning for LSTM model
- **Scikit-learn** - Machine learning utilities
- **NumPy & Pandas** - Data processing

### Infrastructure
- **Docker & Docker Compose** - Containerization
- **Firebase** - Real-time database & authentication
- **Alpha Vantage API** - Stock market data
- **Gunicorn** - Production WSGI server

## 🛠️ Installation & Setup

### Prerequisites
- Docker & Docker Compose (recommended)
- Or: Python 3.11+, Node.js 18+
- Alpha Vantage API key (free at https://www.alphavantage.co/api/)
- Firebase project credentials

### Quick Start with Docker

1. **Clone and configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

2. **Start with Docker Compose**:
   ```bash
   docker-compose up -d
   ```

3. **Access the application**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/api/docs

### Manual Installation

#### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

pip install -r requirements.txt

# Create .env file with your credentials
cp ../.env.example ../.env

# Run development server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Visit http://localhost:3000 in your browser.

## 📖 API Documentation

All API endpoints are documented at: `http://localhost:8000/api/docs`

### Key Endpoints

**Stock Data**
- `GET /api/stocks/data/{symbol}` - Get historical stock data
- `GET /api/stocks/price/{symbol}` - Get current price
- `GET /api/stocks/indicators/{symbol}` - Get technical indicators
- `GET /api/stocks/search` - Search stock symbols

**Predictions**
- `POST /api/predictions/train` - Train LSTM model
- `POST /api/predictions/predict` - Get price predictions
- `GET /api/predictions/model-info` - Get model metadata

**Health**
- `GET /health` - Health check endpoint

## 🤖 How the LSTM Model Works

1. **Data Collection**: Fetches last 100+ days of historical prices
2. **Data Preparation**: Normalizes prices and creates sequences
3. **Model Training**: 2-layer LSTM network with dropout regularization
4. **Prediction**: Generates 30-day forward predictions with confidence intervals
5. **Technical Analysis**: Calculates 5+ technical indicators simultaneously

## 📊 Key Technical Indicators

- **SMA (20/50)**: Identifies trend direction
- **EMA (12/26)**: Weighted moving averages for faster response
- **MACD**: Momentum indicator for trend changes
- **RSI**: Overbought/oversold detector (0-100 scale)
- **Volatility**: Price fluctuation measurement

## 🔐 Configuration

Create `.env` file based on `.env.example`:

```env
# Stock API
ALPHA_VANTAGE_API_KEY=your_key_here

# Firebase
FIREBASE_API_KEY=your_firebase_key
FIREBASE_PROJECT_ID=your_project_id
# ... other Firebase configs

# Model Settings
LSTM_EPOCHS=50
LSTM_BATCH_SIZE=32
LSTM_SEQUENCE_LENGTH=60
LSTM_PREDICTION_DAYS=30
```

## 📦 Deployment

### Docker Deployment
```bash
docker-compose -f docker-compose.yml up -d
```

### Cloud Deployment (AWS/GCP/Azure)

1. **Build images**:
   ```bash
   docker build -f backend/Dockerfile -t stock-prophet-backend .
   docker build -f frontend/Dockerfile -t stock-prophet-frontend .
   ```

2. **Push to registry** (ECR/GCR/ACR):
   ```bash
   docker tag stock-prophet-backend:latest your-registry/stock-prophet-backend
   docker push your-registry/stock-prophet-backend
   ```

3. **Deploy with Kubernetes/Docker Swarm/ECS**

### Environment Variables for Production
- Set `ENVIRONMENT=production`
- Set `DEBUG=False`
- Configure CORS origins
- Use production Firebase config
- Set proper logging levels

## ⚠️ Important Disclaimer

Stock Prophet is for **educational and informational purposes only**. 

- Stock prices are unpredictable and involve risks
- Past performance ≠ future results
- **Always consult a financial advisor before investing**
- We are NOT responsible for financial losses

## 📝 Project Structure

```
.
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── config.py            # Configuration management
│   │   ├── models/
│   │   │   └── lstm_model.py      # LSTM neural network
│   │   ├── routes/
│   │   │   ├── predictions.py     # Prediction endpoints
│   │   │   └── stocks.py          # Stock data endpoints
│   │   ├── services/
│   │   │   ├── stock_data_service.py  # Alpha Vantage integration
│   │   │   └── firebase_service.py     # Firebase operations
│   │   └── __init__.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.vue         # Navigation bar
│   │   │   ├── SearchBox.vue      # Stock search component
│   │   │   └── PredictionCard.vue # Prediction display
│   │   ├── views/
│   │   │   ├── HomeView.vue       # Landing page
│   │   │   ├── PredictView.vue    # Prediction page
│   │   │   ├── AnalyzeView.vue    # Analysis page
│   │   │   └── AboutView.vue      # About page
│   │   ├── services/
│   │   │   ├── api.js             # API client
│   │   │   └── store.js           # State management
│   │   ├── router/
│   │   │   └── index.js           # Route definitions
│   │   ├── App.vue
│   │   └── main.js
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   ├── Dockerfile
│   └── .gitignore
│
├── docker-compose.yml
├── .env.example
└── README.md
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/ -v --cov=app
```

### Frontend Tests
```bash
cd frontend
npm run test
```

## 🔄 CI/CD Pipeline

The application is ready for CI/CD with:
- Automated Docker builds
- Health checks for both services
- Graceful shutdown handling
- Environment-based configuration

## 📚 Learning Resources

This project demonstrates:
- Modern Python web development (FastAPI)
- Deep Learning with TensorFlow/Keras
- Vue.js 3 with Composition API
- Responsive web design
- RESTful API design
- Docker containerization
- Cloud-ready architecture

## 🎓 Perfect For

- Building your portfolio
- Learning machine learning
- Understanding full-stack development
- Practicing DevOps skills
- Impressing employers/interviewers

## 📞 Support

For issues, enhancements, or questions:
1. Check the [API documentation](http://localhost:8000/api/docs)
2. Review error messages carefully
3. Ensure all environment variables are set
4. Check Alpha Vantage API rate limits
5. Verify Firebase configuration

## 📄 License

This project is provided as-is for educational purposes.

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Web framework
- [Vue.js](https://vuejs.org/) - Frontend framework
- [TensorFlow](https://www.tensorflow.org/) - Deep learning
- [Alpha Vantage](https://www.alphavantage.co/) - Market data
- [Firebase](https://firebase.google.com/) - Backend services

---

**Built for Production. Ready for Portfolio. Designed for Success.** 🚀
