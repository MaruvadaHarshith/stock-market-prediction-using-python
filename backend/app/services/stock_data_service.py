import logging
import numpy as np
from typing import List, Dict, Optional
from datetime import datetime, timedelta
import yfinance as yf

logger = logging.getLogger(__name__)

class StockDataService:
    """Service for fetching real-time and historical stock data using yfinance"""
    
    def __init__(self):
        self.cache = {}
    
    def get_stock_data(self, symbol: str, days: int = 100) -> Dict:
        """
        Get historical stock data using yfinance
        
        Args:
            symbol: Stock ticker symbol
            days: Number of days of historical data to fetch
            
        Returns:
            Dictionary with dates, closes, highs, lows, volumes
        """
        try:
            # Download stock data
            stock = yf.Ticker(symbol)
            hist = stock.history(period=f"{days}d")
            
            if hist.empty:
                raise Exception(f"No data found for symbol: {symbol}")
            
            # Convert to required format
            dates = [date.strftime('%Y-%m-%d') for date in hist.index]
            closes = hist['Close'].tolist()
            highs = hist['High'].tolist()
            lows = hist['Low'].tolist()
            volumes = hist['Volume'].astype(int).tolist()
            
            logger.info(f"Fetched {len(closes)} days of data for {symbol}")
            
            return {
                "symbol": symbol,
                "dates": dates,
                "closes": closes,
                "highs": highs,
                "lows": lows,
                "volumes": volumes,
                "last_updated": datetime.now().isoformat()
            }
        
        except Exception as e:
            logger.error(f"Error fetching stock data for {symbol}: {e}")
            raise Exception(f"Failed to fetch data for {symbol}: {str(e)}")
    
    def get_current_price(self, symbol: str) -> float:
        """
        Get current price for a stock using yfinance
        
        Args:
            symbol: Stock ticker symbol
            
        Returns:
            Current price
        """
        try:
            stock = yf.Ticker(symbol)
            hist = stock.history(period="1d")
            
            if hist.empty:
                raise Exception(f"No data found for symbol: {symbol}")
            
            latest_price = float(hist['Close'].iloc[-1])
            logger.info(f"Current price for {symbol}: ${latest_price:.2f}")
            return latest_price
        
        except Exception as e:
            logger.error(f"Error fetching current price for {symbol}: {e}")
            raise
    
    def validate_symbol(self, symbol: str) -> bool:
        """
        Validate if a stock symbol exists using yfinance
        
        Args:
            symbol: Stock ticker symbol
            
        Returns:
            True if symbol is valid, False otherwise
        """
        try:
            stock = yf.Ticker(symbol)
            info = stock.info
            # Check if we got valid data
            return 'symbol' in info or 'shortName' in info or len(stock.history(period="5d")) > 0
        except:
            return False
    
    def get_symbol_search(self, keywords: str) -> List[Dict]:
        """
        Search for stock symbols by keywords
        Note: yfinance doesn't have a search API, so we return common symbols
        
        Args:
            keywords: Search keywords
            
        Returns:
            List of matching symbols with info
        """
        # Common stock symbols users might search for
        common_symbols = {
            'AAPL': {'name': 'Apple Inc.', 'type': 'Equity'},
            'GOOGL': {'name': 'Alphabet Inc. (Google)', 'type': 'Equity'},
            'GOOG': {'name': 'Alphabet Inc. Class C', 'type': 'Equity'},
            'MSFT': {'name': 'Microsoft Corporation', 'type': 'Equity'},
            'AMZN': {'name': 'Amazon.com Inc.', 'type': 'Equity'},
            'TSLA': {'name': 'Tesla Inc.', 'type': 'Equity'},
            'META': {'name': 'Meta Platforms Inc.', 'type': 'Equity'},
            'NVDA': {'name': 'NVIDIA Corporation', 'type': 'Equity'},
            'NFLX': {'name': 'Netflix Inc.', 'type': 'Equity'},
            'AMD': {'name': 'Advanced Micro Devices', 'type': 'Equity'},
        }
        
        results = []
        keywords_lower = keywords.lower()
        
        for symbol, data in common_symbols.items():
            if keywords_lower in symbol.lower() or keywords_lower in data['name'].lower():
                results.append({
                    "symbol": symbol,
                    "name": data['name'],
                    "type": data['type'],
                    "region": "US"
                })
        
        return results[:10]
    
    def get_technical_indicators(self, symbol: str) -> Dict:
        """
        Calculate technical indicators for a stock
        
        Args:
            symbol: Stock ticker symbol
            
        Returns:
            Dictionary with technical indicators
        """
        try:
            # Get 200 days of data for better indicator calculation
            stock = yf.Ticker(symbol)
            hist = stock.history(period="200d")
            
            if hist.empty:
                raise Exception(f"No data found for symbol: {symbol}")
            
            closes = hist['Close'].values
            current_price = float(closes[-1])
            
            # Calculate SMAs
            sma_20 = float(np.mean(closes[-20:])) if len(closes) >= 20 else current_price
            sma_50 = float(np.mean(closes[-50:])) if len(closes) >= 50 else current_price
            
            # Calculate EMAs
            ema_12 = self._calculate_ema(closes, 12)
            ema_26 = self._calculate_ema(closes, 26)
            
            # Calculate MACD
            macd = ema_12 - ema_26
            
            # Calculate RSI
            rsi = self._calculate_rsi(closes, period=14)
            
            # Calculate volatility (standard deviation of returns)
            if len(closes) > 1:
                returns = np.diff(closes) / closes[:-1]
                volatility = float(np.std(returns))
            else:
                volatility = 0.0
            
            return {
                "current_price": current_price,
                "sma_20": sma_20,
                "sma_50": sma_50,
                "ema_12": ema_12,
                "ema_26": ema_26,
                "macd": macd,
                "rsi": rsi,
                "volatility": volatility
            }
        
        except Exception as e:
            logger.error(f"Error calculating technical indicators for {symbol}: {e}")
            raise
    
    def _calculate_ema(self, prices: np.ndarray, period: int) -> float:
        """Calculate Exponential Moving Average"""
        if len(prices) < period:
            return float(prices[-1])
        
        multiplier = 2 / (period + 1)
        ema = np.mean(prices[:period])  # Start with SMA
        
        for price in prices[period:]:
            ema = (price * multiplier) + (ema * (1 - multiplier))
        
        return float(ema)
    
    def _calculate_rsi(self, prices: np.ndarray, period: int = 14) -> float:
        """Calculate Relative Strength Index"""
        if len(prices) < period + 1:
            return 50.0  # Neutral RSI
        
        deltas = np.diff(prices)
        gains = np.where(deltas > 0, deltas, 0)
        losses = np.where(deltas < 0, -deltas, 0)
        
        avg_gain = np.mean(gains[-period:])
        avg_loss = np.mean(losses[-period:])
        
        if avg_loss == 0:
            return 100.0
        
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        
        return float(rsi)

stock_service = StockDataService()
