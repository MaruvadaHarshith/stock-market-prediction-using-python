"""
Stock Price Prediction Quick Start Guide

This script demonstrates how to use the Stock Prophet application programmatically.
"""

import requests
import json
from datetime import datetime

# API Configuration
API_BASE_URL = "http://localhost:8000/api"

class StockProphet:
    """Client for Stock Prophet API"""
    
    def __init__(self, base_url=API_BASE_URL):
        self.base_url = base_url
    
    def get_stock_data(self, symbol, days=100):
        """Fetch historical stock data"""
        url = f"{self.base_url}/stocks/data/{symbol}?days={days}"
        response = requests.get(url)
        return response.json()
    
    def get_current_price(self, symbol):
        """Get current stock price"""
        url = f"{self.base_url}/stocks/price/{symbol}"
        response = requests.get(url)
        return response.json()
    
    def get_technical_indicators(self, symbol):
        """Get technical analysis indicators"""
        url = f"{self.base_url}/stocks/indicators/{symbol}"
        response = requests.get(url)
        return response.json()
    
    def search_stocks(self, keywords):
        """Search for stocks by keywords"""
        url = f"{self.base_url}/stocks/search?keywords={keywords}"
        response = requests.get(url)
        return response.json()
    
    def predict_price(self, symbol, days=30):
        """Get price prediction"""
        url = f"{self.base_url}/predictions/predict/{symbol}?days={days}"
        response = requests.get(url)
        return response.json()
    
    def train_model(self, symbol, epochs=50, batch_size=32):
        """Train LSTM model on new data"""
        url = f"{self.base_url}/predictions/train"
        data = {
            "symbol": symbol,
            "epochs": epochs,
            "batch_size": batch_size
        }
        response = requests.post(url, json=data)
        return response.json()
    
    def get_model_info(self):
        """Get model information"""
        url = f"{self.base_url}/predictions/model-info"
        response = requests.get(url)
        return response.json()

# Example usage
if __name__ == "__main__":
    client = StockProphet()
    
    print("Stock Prophet - Quick Start Example")
    print("=" * 50)
    
    # Example 1: Get current price
    print("\n1. Getting current price for Apple (AAPL)...")
    try:
        price_data = client.get_current_price("AAPL")
        print(f"   Current Price: ${price_data['current_price']}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Example 2: Get technical indicators
    print("\n2. Getting technical indicators for AAPL...")
    try:
        indicators = client.get_technical_indicators("AAPL")
        print(f"   SMA 20: ${indicators['sma_20']:.2f}")
        print(f"   RSI: {indicators['rsi']:.2f}")
        print(f"   MACD: {indicators['macd']:.4f}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Example 3: Search stocks
    print("\n3. Searching for Microsoft stocks...")
    try:
        results = client.search_stocks("Microsoft")
        for result in results[:3]:
            print(f"   {result['symbol']} - {result['name']}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Example 4: Get prediction
    print("\n4. Getting 30-day price prediction for Google (GOOGL)...")
    try:
        prediction = client.predict_price("GOOGL")
        avg_price = sum(prediction['predicted_prices']) / len(prediction['predicted_prices'])
        print(f"   Current Price: ${prediction['current_price']}")
        print(f"   Average Predicted (30 days): ${avg_price:.2f}")
        print(f"   Prediction Period: {len(prediction['dates'])} days")
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n" + "=" * 50)
    print("For more information, visit: http://localhost:8000/api/docs")
