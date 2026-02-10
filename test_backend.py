#!/usr/bin/env python3
"""
Quick test script to verify backend is working
Run with: python test_backend.py
"""

import requests
import time

API_URL = "http://localhost:8000"

def test_health():
    """Test health check endpoint"""
    try:
        response = requests.get(f"{API_URL}/health")
        print(f"✓ Health Check: {response.status_code}")
        return True
    except Exception as e:
        print(f"✗ Health Check Failed: {e}")
        return False

def test_stock_price():
    """Test getting current stock price"""
    try:
        response = requests.get(f"{API_URL}/api/stocks/price/AAPL")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Stock Price (AAPL): ${data['current_price']}")
            return True
    except Exception as e:
        print(f"✗ Stock Price Failed: {e}")
        return False

def test_stock_search():
    """Test stock search"""
    try:
        response = requests.get(f"{API_URL}/api/stocks/search?keywords=Apple")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Stock Search: Found {len(data)} results")
            return True
    except Exception as e:
        print(f"✗ Stock Search Failed: {e}")
        return False

def test_technical_indicators():
    """Test technical indicators"""
    try:
        response = requests.get(f"{API_URL}/api/stocks/indicators/AAPL")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Technical Indicators: RSI={data['rsi']:.2f}, Volatility={data['volatility']:.4f}")
            return True
    except Exception as e:
        print(f"✗ Technical Indicators Failed: {e}")
        return False

def test_model_info():
    """Test model info endpoint"""
    try:
        response = requests.get(f"{API_URL}/api/predictions/model-info")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Model Info: {data['model_type']} - Trained: {data['is_trained']}")
            return True
    except Exception as e:
        print(f"✗ Model Info Failed: {e}")
        return False

def main():
    print("=" * 50)
    print("Stock Prophet Backend Test Suite")
    print("=" * 50)
    
    # Wait for server
    print("\nWaiting for server to be ready...")
    for i in range(30):
        try:
            requests.get(f"{API_URL}/health")
            break
        except:
            if i == 29:
                print("✗ Server not responding after 30 seconds")
                return
            time.sleep(1)
    
    print("\nRunning tests...\n")
    
    tests = [
        test_health,
        test_model_info,
        test_stock_price,
        test_stock_search,
        test_technical_indicators,
    ]
    
    results = []
    for test in tests:
        results.append(test())
    
    print("\n" + "=" * 50)
    passed = sum(results)
    total = len(results)
    print(f"Results: {passed}/{total} tests passed")
    print("=" * 50)
    
    if passed == total:
        print("✓ All tests passed! Backend is working correctly.")
    else:
        print("✗ Some tests failed. Check the errors above.")

if __name__ == "__main__":
    main()
