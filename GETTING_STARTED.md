File: GETTING_STARTED.md

# 🚀 Getting Started with Stock Prophet

A complete guide to set up and start using the Stock Prophet application.

## ⚡ 5-Minute Quick Start (Docker)

### Prerequisites
- Docker & Docker Compose ([Install here](https://docs.docker.com/get-docker/))
- Free API key from [Alpha Vantage](https://www.alphavantage.co/api/)

### Steps

1. **Clone/Download the project**
   ```bash
   cd Stock\ market\ prediction
   ```

2. **Configure API Keys**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add:
   - `ALPHA_VANTAGE_API_KEY` - Your free Alpha Vantage API key
   - Firebase credentials (optional for demo)

3. **Start Everything**
   ```bash
   # On macOS/Linux
   chmod +x setup.sh
   ./setup.sh
   
   # Or use Docker Compose directly
   docker-compose up -d
   ```

4. **Open in Browser**
   - Frontend: http://localhost:3000
   - API Docs: http://localhost:8000/api/docs

✅ **Done!** You're ready to predict stock prices!

---

## 📝 First Steps

### 1️⃣ Make Your First Prediction

1. Go to http://localhost:3000
2. Click "Predict" or type a stock symbol (try AAPL, GOOGL, MSFT)
3. View predictions, charts, and technical indicators

### 2️⃣ Understand the Predictions

The app shows:
- **30-Day Price Prediction**: AI-generated prices for next 30 days
- **Confidence Intervals**: Upper/lower bounds of prediction accuracy
- **Technical Indicators**: SMA, RSI, MACD, Volatility
- **Interactive Charts**: Zoom, pan, and analyze trends

### 3️⃣ Try Popular Stocks

Popular stocks to test:
- AAPL (Apple)
- GOOGL (Google)
- MSFT (Microsoft)
- AMZN (Amazon)
- TSLA (Tesla)
- NVDA (NVIDIA)

---

## 🔧 Manual Setup (Without Docker)

### Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate        # Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp ../.env.example ../.env
# Edit ../.env with your API keys

# Run server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup (New Terminal)
```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Now access http://localhost:3000

---

## 📚 Understanding the Features

### Stock Data Features
- **Real-Time Prices**: Current stock prices via Alpha Vantage API
- **Historical Data**: Up to 100+ days of price history
- **Stock Search**: Find stocks by name or symbol

### Prediction Features
- **LSTM Neural Network**: Advanced deep learning model
- **30-Day Forecast**: Price predictions with confidence intervals
- **Technical Indicators**: 5+ financial indicators
- **Model Training**: Train on fresh data for any stock

### User Interface
- **Beautiful Dashboard**: Modern, responsive design
- **Dark Mode**: Easy on the eyes at night
- **Interactive Charts**: Chart.js powered visualizations
- **Mobile Responsive**: Works on all devices

---

## 🔌 API Endpoints Quick Reference

### Stock Data
```bash
# Get current price
curl http://localhost:8000/api/stocks/price/AAPL

# Get technical indicators
curl http://localhost:8000/api/stocks/indicators/AAPL

# Search stocks
curl http://localhost:8000/api/stocks/search?keywords=Apple

# Get historical data
curl http://localhost:8000/api/stocks/data/AAPL?days=100
```

### Predictions
```bash
# Get 30-day prediction
curl http://localhost:8000/api/predictions/predict/AAPL?days=30

# Train model
curl -X POST http://localhost:8000/api/predictions/train \
  -H "Content-Type: application/json" \
  -d '{"symbol": "AAPL", "epochs": 50, "batch_size": 32}'

# Model info
curl http://localhost:8000/api/predictions/model-info
```

Full API docs at: http://localhost:8000/api/docs

---

## ⚙️ Configuration

### Important Settings in `.env`

```env
# Stock API (FREE tier available)
ALPHA_VANTAGE_API_KEY=your_key_here

# LSTM Model Parameters
LSTM_SEQUENCE_LENGTH=60      # Days to look back
LSTM_PREDICTION_DAYS=30      # Days to predict
LSTM_EPOCHS=50               # Training iterations
LSTM_BATCH_SIZE=32           # Batch size for training

# API Settings
RATE_LIMIT_REQUESTS=100      # Max requests per period
RATE_LIMIT_PERIOD=3600       # Time period in seconds
```

---

## 🐛 Troubleshooting

### "API Key Invalid" Error
- Get free key: https://www.alphavantage.co/api/
- Add to .env: `ALPHA_VANTAGE_API_KEY=your_key_here`
- Restart the app

### "Too Many Requests" Error
- Alpha Vantage free: 5 requests/minute
- Wait a bit and try again
- Or upgrade to paid tier

### Frontend not connecting to backend
- Check if backend is running: http://localhost:8000/health
- Check browser console for errors (F12)
- Verify API URL in frontend environment

### Prediction takes too long
- LSTM predictions normally take 1-5 seconds
- Increase timeout in network settings
- Check system resource usage

### Database connection errors
- Firebase config in .env (needed for saving predictions)
- Not needed for basic predictions
- App works without Firebase in demo mode

---

## 🎯 Next Steps

### Learn the Code
- Backend: `backend/app/` directory
  - `main.py` - FastAPI application
  - `models/lstm_model.py` - Neural network
  - `services/` - API integrations

- Frontend: `frontend/src/` directory
  - `components/` - Reusable UI components
  - `views/` - Full pages
  - `services/api.js` - API client

### Deploy to Cloud
- See [DEPLOYMENT.md](DEPLOYMENT.md) for:
  - Docker deployment
  - Kubernetes setup
  - AWS/GCP/Azure guides

### Customize & Extend
- Add more technical indicators
- Improve LSTM architecture
- Add more prediction models
- Implement user authentication
- Add watchlist features
- Export predictions

---

## 📊 Example: Complete Prediction Flow

```python
# Using the API directly
import requests

# 1. Get current price
price_response = requests.get(
    'http://localhost:8000/api/stocks/price/AAPL'
)
current_price = price_response.json()['current_price']

# 2. Get technical indicators
indicators = requests.get(
    'http://localhost:8000/api/stocks/indicators/AAPL'
).json()

# 3. Get 30-day prediction
prediction = requests.get(
    'http://localhost:8000/api/predictions/predict/AAPL?days=30'
).json()

# Now you have:
# - current_price: Today's price
# - indicators: RSI, MACD, SMA, etc.
# - prediction['predicted_prices']: Next 30 days
# - prediction['confidence_intervals']: Uncertainty ranges
```

---

## 💡 Tips for Best Results

1. **Use Recent Data**
   - Train model on latest 252 days (~1 year)
   - Recent data is more relevant

2. **Check Technical Indicators**
   - RSI > 70 = Overbought (caution)
   - RSI < 30 = Oversold (opportunity)
   - MACD positive = Bullish signal

3. **Understand Confidence**
   - Wider confidence intervals = less certain
   - Helps with risk assessment

4. **Multiple Stocks**
   - Compare predictions across sector
   - Identify market trends

5. **Regular Updates**
   - Retrain model weekly with new data
   - Improves long-term accuracy

---

## ⚠️ Important Disclaimer

🔴 **Stock Market Disclaimer**

This application is for **EDUCATIONAL PURPOSES ONLY**.

- Predictions are NOT investment advice
- Stock markets are unpredictable
- Past performance ≠ future results
- **Always consult a financial advisor**
- **You assume all risk from using this**
- Creators are NOT responsible for losses

Stock Prophet is a learning tool, not a trading system.

---

## 🆘 Need Help?

### Resources
- API Documentation: http://localhost:8000/api/docs
- GitHub Issues: Create an issue with details
- Reread the README.md for more info
- Check DEPLOYMENT.md for deployment help

### Debug Mode
```bash
# Enable debug logging
export DEBUG=True
# Then restart the backend
```

### Logs
```bash
# Docker logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Or check file system logs
tail -f logs/application.log
```

---

## 🎓 Learning Path

1. **Week 1**: Set up, make predictions, explore UI
2. **Week 2**: Study the code, understand LSTM
3. **Week 3**: Deploy to cloud, customize
4. **Week 4**: Build additional features

Perfect for portfolio building! 🚀

---

**Happy predicting! 📈**

Questions? Check the documentation or explore the code!
