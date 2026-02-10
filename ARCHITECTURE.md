File: ARCHITECTURE.md

# Stock Prophet - Architecture Documentation

## 🏗️ System Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                      End User Browser                       │
│                  (http://localhost:3000)                    │
└────────────────────────────┬────────────────────────────────┘
                             │ HTTPS/HTTP
                             ↓
┌─────────────────────────────────────────────────────────────┐
│                   Vue.js 3 Frontend App                     │
├─────────────────────────────────────────────────────────────┤
│ • Single Page App (SPA) with Vite bundler                   │
│ • Responsive UI with Tailwind-inspired styling              │
│ • Real-time chart visualization (Chart.js)                  │
│ • State management with Composition API                     │
│ • Dark mode support                                         │
│ • Components: Navbar, SearchBox, PredictionCard             │
│ • Views: Home, Predict, Analyze, About                      │
└────────────────────────────┬────────────────────────────────┘
                             │ RESTful API calls
                             ↓
┌─────────────────────────────────────────────────────────────┐
│                 FastAPI Backend Server                      │
│              (http://localhost:8000/api)                    │
├─────────────────────────────────────────────────────────────┤
│            ┌──────────────────────────────────┐             │
│            │      FastAPI Application          │             │
│            │  • CORS enabled                  │             │
│            │  • Request logging               │             │
│            │  • Error handling                │             │
│            │  • API documentation (Swagger)   │             │
│            └──────────────────────────────────┘             │
│                         │                                   │
│        ┌────────────────┼────────────────┐                 │
│        ↓                ↓                ↓                 │
│   ┌─────────┐    ┌──────────┐     ┌─────────────┐        │
│   │Stocks   │    │Predictions│     │Health Check │        │
│   │Routes   │    │Routes     │     │Endpoint     │        │
│   └────┬────┘    └──────┬────┘     └─────────────┘        │
│        │                 │                                  │
│        ↓                 ↓                                  │
│   ┌──────────────────────────────────┐                    │
│   │         Core Services             │                    │
│   │  • Stock Data Service             │                    │
│   │  • LSTM Model Service             │                    │
│   │  • Firebase Service               │                    │
│   └──────────────────────────────────┘                    │
│        │                 │                                  │
└────────┼─────────────────┼──────────────────────────────────┘
         │                 │
         ↓                 ↓
    ┌─────────────┐  ┌──────────────┐
    │Alpha Vantage│  │LSTM Neural   │
    │Stock API    │  │Network Model │
    │(Real-time   │  │(TensorFlow)  │
    │ market data)│  │              │
    └─────────────┘  └──────────────┘
         │
         ↓
    ┌─────────────┐
    │ Firebase    │
    │ Database &  │
    │ Auth        │
    └─────────────┘
```

## 📁 Project Structure

```
Stock market prediction/
├── backend/                          # FastAPI backend
│   ├── app/
│   │   ├── main.py                  # FastAPI app entry point
│   │   ├── config.py                # Configuration & settings
│   │   │
│   │   ├── models/
│   │   │   ├── lstm_model.py        # LSTM neural network implementation
│   │   │   └── __init__.py
│   │   │
│   │   ├── routes/
│   │   │   ├── predictions.py       # /api/predictions endpoints
│   │   │   ├── stocks.py            # /api/stocks endpoints
│   │   │   └── __init__.py
│   │   │
│   │   ├── services/
│   │   │   ├── stock_data_service.py # Alpha Vantage API integration
│   │   │   ├── firebase_service.py   # Firebase database operations
│   │   │   └── __init__.py
│   │   │
│   │   └── __init__.py
│   │
│   ├── requirements.txt             # Python dependencies
│   ├── Dockerfile                   # Docker image definition
│   ├── .dockerignore               # Docker ignore patterns
│   ├── .gitignore                  # Git ignore patterns
│   └── models/                     # Saved ML models (generated)
│       ├── lstm_model.h5           # Trained LSTM weights
│       └── scaler.pkl              # Data normalizer
│
├── frontend/                         # Vue.js frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.vue          # Navigation component
│   │   │   ├── SearchBox.vue       # Stock search component
│   │   │   └── PredictionCard.vue  # Prediction display component
│   │   │
│   │   ├── views/
│   │   │   ├── HomeView.vue        # Landing/home page
│   │   │   ├── PredictView.vue     # Prediction results page
│   │   │   ├── AnalyzeView.vue     # Technical analysis page
│   │   │   └── AboutView.vue       # About/info page
│   │   │
│   │   ├── services/
│   │   │   ├── api.js              # API client & endpoints
│   │   │   └── store.js            # Global state management
│   │   │
│   │   ├── router/
│   │   │   └── index.js            # Route definitions
│   │   │
│   │   ├── App.vue                 # Root app component
│   │   └── main.js                 # Vue app initialization
│   │
│   ├── public/                      # Static assets
│   ├── package.json                # Node.js dependencies
│   ├── vite.config.js             # Vite bundler config
│   ├── index.html                 # HTML entry point
│   ├── Dockerfile                 # Docker image for frontend
│   ├── .dockerignore              # Docker ignore
│   └── .gitignore                 # Git ignore
│
├── docker-compose.yml              # Multi-container orchestration
├── .env.example                    # Environment variables template
├── .dockerignore                   # Root Docker ignore
├── README.md                       # Project documentation
├── GETTING_STARTED.md              # Quick start guide
├── DEPLOYMENT.md                   # Deployment instructions
├── ARCHITECTURE.md                 # This file
├── setup.sh                        # macOS/Linux setup script
├── setup.bat                       # Windows setup script
├── example_usage.py                # Python API client example
└── test_backend.py                 # Backend test script
```

## 🔄 Data Flow

### Stock Price Prediction Flow

```
User Input (Stock Symbol)
        ↓
Frontend SearchBox Component
        ↓
API Call: POST /api/predictions/predict
        ↓
Backend - predictions.py route
        ↓
├─→ Validate Symbol
├─→ Fetch Historical Data (Stock Data Service)
│   ├─→ Alpha Vantage API
│   └─→ Cache results (5 min TTL)
├─→ Prepare Data (normalize, sequence)
├─→ LSTM Model Prediction
│   ├─→ Load or create LSTM model
│   ├─→ Forward pass through network
│   └─→ Calculate confidence intervals
├─→ Get Technical Indicators
│   ├─→ SMA, EMA calculations
│   ├─→ RSI, MACD calculations
│   └─→ Volatility metrics
├─→ Save to Firebase (async)
└─→ Return JSON Response
        ↓
Frontend receives prediction data
        ↓
PredictionCard Component
        ↓
├─→ Render Chart (Chart.js)
├─→ Display Indicators
├─→ Show Predictions
└─→ User sees results!
```

### Model Training Flow

```
Training Request (symbol, epochs, batch_size)
        ↓
Backend - predictions.py
        ↓
├─→ Fetch 252 days of data
├─→ Normalize prices (MinMaxScaler)
├─→ Create sequences (60 days → 1 day)
├─→ Build LSTM Model (if new)
│   ├─→ Layer 1: LSTM(50) + Dropout(0.2)
│   ├─→ Layer 2: LSTM(50) + Dropout(0.2)
│   ├─→ Layer 3: LSTM(50) + Dropout(0.2)
│   └─→ Output: Dense(1)
├─→ Fit model on training data
├─→ Save weights to disk
└─→ Return training metrics
```

## 🧠 LSTM Model Architecture

```
Input Layer (60 time steps)
        ↓
LSTM Layer 1 (50 units)
├─ Return sequences: True (needed for next layer)
├─ Dropout: 20% (regularization)
└─ Activation: Tanh (default)
        ↓
LSTM Layer 2 (50 units)
├─ Return sequences: True
├─ Dropout: 20%
└─ Activation: Tanh
        ↓
LSTM Layer 3 (50 units)
├─ Return sequences: False (final layer)
├─ Dropout: 20%
└─ Activation: Tanh
        ↓
Dense Output Layer (1 unit)
├─ Activation: Linear (regression)
└─ Output: Predicted price for next day
        ↓
Loss Function: Mean Squared Error
Optimizer: Adam (learning rate: 0.001)
```

### Why LSTM?
- **Handles Sequences**: Models time dependencies
- **Long-term Memory**: Captures trends over time
- **Avoids Vanishing Gradient**: Better than basic RNN
- **Dropout**: Prevents overfitting

## 🔌 API Endpoints

### Stock Data Endpoints

```
GET /api/stocks/data/{symbol}
├─ Query: days (1-365)
├─ Returns: Historical prices, volumes, dates
└─ Cache: 5 minutes

GET /api/stocks/price/{symbol}
├─ Returns: Current price, timestamp
└─ Cache: 5 minutes

GET /api/stocks/indicators/{symbol}
├─ Returns: SMA, EMA, RSI, MACD, Volatility
└─ Cache: 5 minutes

GET /api/stocks/search
├─ Query: keywords
├─ Returns: Matching stock symbols
└─ Rate limited: 5 requests/minute

GET /api/stocks/validate/{symbol}
├─ Returns: True if symbol exists
└─ Rate limited
```

### Prediction Endpoints

```
POST /api/predictions/train
├─ Body: {symbol, epochs, batch_size}
├─ Returns: Training loss, metrics
└─ Long operation (may take 30s+)

GET /api/predictions/predict/{symbol}
├─ Query: days (1-30)
├─ Returns: Prices, confidence, indicators
└─ Cache: 1 hour per symbol

GET /api/predictions/model-info
├─ Returns: Model status, creation date
└─ Cache: Always fresh
```

### System Endpoints

```
GET /health
├─ Returns: 200 OK if healthy
└─ Used by load balancers

GET /
└─ Returns: API information
```

## 📊 Technical Indicators

### Simple Moving Average (SMA)
- Averages price over N days
- SMA 20: Recent trend
- SMA 50: Longer-term trend
- **Use**: Identify support/resistance

### Exponential Moving Average (EMA)
- Weighted moving average (recent prices matter more)
- EMA 12 & 26: Faster response than SMA
- **Use**: Catch trend changes faster

### Relative Strength Index (RSI)
- Momentum indicator (0-100 scale)
- RSI > 70: Overbought (potential pullback)
- RSI < 30: Oversold (potential bounce)
- **Use**: Identify reversal points

### MACD (Moving Average Convergence Divergence)
- Difference between 12-day and 26-day EMA
- Positive MACD: Bullish momentum
- Negative MACD: Bearish momentum
- **Use**: Confirm trend changes

### Volatility (Standard Deviation)
- Measures price fluctuation
- High volatility: Higher risk
- Low volatility: More stable
- **Use**: Risk assessment

## 🗄️ Database Schema (Firebase)

```
/users/{userId}
├─ /predictions
│  ├─ /{symbol}
│  │  ├─ /{timestamp}
│  │  │  ├─ symbol: string
│  │  │  ├─ dates: [string]
│  │  │  ├─ predicted_prices: [float]
│  │  │  ├─ confidence_intervals: [float]
│  │  │  ├─ technical_indicators: object
│  │  │  └─ created_at: timestamp
│  │  └─ ...
│  └─ ...
└─ /watchlist
   ├─ symbols: [string]
   └─ updated_at: timestamp

/stocks/{symbol}
├─ /analysis
│  ├─ /{timestamp}
│  │  ├─ sma_20: float
│  │  ├─ sma_50: float
│  │  ├─ rsi: float
│  │  ├─ macd: float
│  │  └─ updated_at: timestamp
│  └─ ...
└─ ...

/analytics
├─ /usage
│  ├─ /{timestamp}
│  │  ├─ user_id: string
│  │  ├─ endpoint: string
│  │  └─ status_code: int
│  └─ ...
└─ ...
```

## 🔐 Security Features

### Input Validation
- Stock symbol length (1-10 chars)
- Days parameter (1-365)
- API key validation
- Request rate limiting

### API Security
- CORS enabled (configurable origins)
- HTTPS ready for production
- Request logging for audit trail
- Error messages don't leak info

### Data Privacy
- Firebase security rules
- User data isolation
- No credit card/SSN storage
- Encrypted in transit

## ⚡ Performance Considerations

### Frontend Optimization
- Webpack code splitting
- Lazy loading of routes
- Component-level code splitting
- CSS minification
- Image optimization

### Backend Optimization
- Request caching (5 min for stock data)
- Model prediction caching (1 hour)
- Connection pooling
- Async background tasks
- Gzip compression

### Database
- Firebase auto-scaling
- Indexed queries
- Connection pooling
- Data archival strategy

## 📈 Scalability

### Horizontal Scaling
```
Load Balancer (Ha Proxy / nginx)
    ├─→ Backend Instance 1
    ├─→ Backend Instance 2
    ├─→ Backend Instance 3
    └─→ Backend Instance N

Shared Resources:
    ├─ Firebase (auto-scaling)
    ├─ Model cache (Redis optional)
    └─ Static files (CDN)
```

### Caching Strategy
```
Request
  ├─ Check local cache
  ├─ Check distributed cache (Redis)
  ├─ Fetch from API
  ├─ Store in cache
  └─ Return to client
```

## 🧪 Testing Strategy

### Unit Tests
- Individual functions
- Model training
- Data processing

### Integration Tests
- API endpoints
- Database operations
- Third-party API calls

### End-to-End Tests
- Complete user flows
- UI interactions
- Full prediction pipeline

## 📚 Dependencies Overview

### Backend
- **FastAPI**: Web framework
- **TensorFlow/Keras**: Deep learning
- **Scikit-learn**: Data preprocessing
- **Requests**: HTTP client
- **NumPy/Pandas**: Data processing
- **Firebase-admin**: Database
- **Gunicorn**: Production server

### Frontend
- **Vue 3**: UI framework
- **Vite**: Build tool
- **Vue Router**: Routing
- **Chart.js**: Data visualization

## 🚀 Deployment Architecture

### Docker Compose (Local/Single Server)
```
docker-compose.yml
├─ Backend service
│  ├─ Dockerfile (Python 3.11)
│  ├─ Port 8000
│  └─ 4 Gunicorn workers
├─ Frontend service
│  ├─ Dockerfile (Node 18)
│  ├─ Port 3000
│  └─ Serve static files
└─ On same network
```

### Kubernetes (Advanced)
```
stock-prophet namespace
├─ Backend Deployment
│  ├─ 3-5 replicas
│  ├─ Horizontal Pod Autoscaler
│  ├─ Service (internal)
│  └─ ConfigMap for config
├─ Frontend Deployment
│  ├─ 2-3 replicas
│  ├─ Service (LoadBalancer)
│  └─ Ingress for routing
└─ Shared:
   ├─ ConfigMap (settings)
   ├─ Secret (API keys)
   └─ PersistentVolume (models)
```

## 📊 Monitoring & Logging

### Metrics to Track
- API response time
- Prediction accuracy
- Cache hit rate
- Error rates
- Model training loss
- Server resource usage

### Logging
- Request/response logs
- Model training logs
- Error stack traces
- Performance metrics
- User activity audit trail

## 🔄 Lifecycle Management

### Model Updates
- Weekly retraining recommended
- Monthly full refresh
- Backup old models
- Version tracking

### Dependency Updates
- Monthly npm audit
- Quarterly pip packages
- Security patches immediately
- Test before deployment

## 📝 Best Practices

1. **Always validate input** - Never trust user data
2. **Cache aggressively** - But invalidate carefully
3. **Log everything** - helps with debugging
4. **Monitor models** - Track prediction errors
5. **Backup regularly** - Don't lose data
6. **Document changes** - Future you will thank you
7. **Automate deployment** - Less human error
8. **Test thoroughly** - Catch bugs early

---

This architecture is designed to be:
- ✅ Scalable
- ✅ Maintainable
- ✅ Secure
- ✅ Performance-optimized
- ✅ Production-ready
