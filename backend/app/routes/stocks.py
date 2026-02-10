import logging
from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

from app.services.stock_data_service import StockDataService
from app.services.firebase_service import firebase_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/stocks", tags=["stocks"])
stock_service = StockDataService()

# Models
class StockDataResponse(BaseModel):
    symbol: str
    dates: List[str]
    closes: List[float]
    highs: List[float]
    lows: List[float]
    volumes: List[int]
    last_updated: str

class CurrentPriceResponse(BaseModel):
    symbol: str
    current_price: float
    timestamp: str

class TechnicalIndicatorsResponse(BaseModel):
    symbol: str
    current_price: float
    sma_20: float
    sma_50: float
    ema_12: float
    ema_26: float
    macd: float
    rsi: float
    volatility: float

class SymbolSearchResult(BaseModel):
    symbol: str
    name: str
    type: str
    region: str

class WatchlistRequest(BaseModel):
    symbols: List[str] = Field(..., min_items=1, max_items=50)

class WatchlistResponse(BaseModel):
    symbols: List[str]
    updated_at: str

@router.get("/data/{symbol}", response_model=StockDataResponse)
async def get_stock_data(
    symbol: str,
    days: int = 100
):
    """
    Get historical stock data
    
    Parameters:
    - symbol: Stock ticker symbol (e.g., AAPL, GOOGL)
    - days: Number of days of historical data (1-365)
    """
    try:
        if not 1 <= days <= 365:
            raise HTTPException(status_code=400, detail="Days must be between 1 and 365")
        
        logger.info(f"Fetching stock data for {symbol}")
        data = stock_service.get_stock_data(symbol.upper(), days=days)
        return data
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching stock data: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/price/{symbol}", response_model=CurrentPriceResponse)
async def get_current_price(symbol: str):
    """
    Get current price for a stock
    """
    try:
        logger.info(f"Fetching current price for {symbol}")
        price = stock_service.get_current_price(symbol.upper())
        
        return CurrentPriceResponse(
            symbol=symbol.upper(),
            current_price=price,
            timestamp=datetime.now().isoformat()
        )
    
    except Exception as e:
        logger.error(f"Error fetching price: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/indicators/{symbol}", response_model=TechnicalIndicatorsResponse)
async def get_technical_indicators(symbol: str):
    """
    Get technical indicators for a stock
    
    Returns:
    - SMA (Simple Moving Average): 20 and 50 days
    - EMA (Exponential Moving Average): 12 and 26 days
    - MACD (Moving Average Convergence Divergence)
    - RSI (Relative Strength Index)
    - Volatility (Standard Deviation)
    """
    try:
        logger.info(f"Calculating indicators for {symbol}")
        indicators = stock_service.get_technical_indicators(symbol.upper())
        
        return TechnicalIndicatorsResponse(
            symbol=symbol.upper(),
            **indicators
        )
    
    except Exception as e:
        logger.error(f"Error calculating indicators: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/search", response_model=List[SymbolSearchResult])
async def search_symbols(keywords: str):
    """
    Search for stock symbols by keywords
    
    Parameters:
    - keywords: Search keywords (e.g., "Apple", "Microsoft")
    """
    try:
        if not keywords or len(keywords) < 2:
            raise HTTPException(status_code=400, detail="Keywords must be at least 2 characters")
        
        logger.info(f"Searching for symbols: {keywords}")
        results = stock_service.get_symbol_search(keywords)
        return results
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Search error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/watchlist/{user_id}", response_model=WatchlistResponse)
async def update_watchlist(
    user_id: str,
    request: WatchlistRequest,
    background_tasks: BackgroundTasks
):
    """
    Update user's watchlist
    """
    try:
        # Validate symbols
        for symbol in request.symbols:
            if not 1 <= len(symbol) <= 10:
                raise HTTPException(status_code=400, detail=f"Invalid symbol: {symbol}")
        
        # Save to Firebase asynchronously
        background_tasks.add_task(
            firebase_service.save_user_watchlist,
            user_id=user_id,
            watchlist=request.symbols
        )
        
        logger.info(f"Watchlist updated for {user_id}")
        
        return WatchlistResponse(
            symbols=request.symbols,
            updated_at=datetime.now().isoformat()
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Watchlist update error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/watchlist/{user_id}", response_model=WatchlistResponse)
async def get_watchlist(user_id: str):
    """
    Get user's watchlist
    """
    try:
        symbols = firebase_service.get_user_watchlist(user_id)
        return WatchlistResponse(
            symbols=symbols,
            updated_at=datetime.now().isoformat()
        )
    except Exception as e:
        logger.error(f"Error retrieving watchlist: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/validate/{symbol}")
async def validate_symbol(symbol: str):
    """
    Validate if a stock symbol exists
    """
    try:
        is_valid = stock_service.validate_symbol(symbol.upper())
        return {
            "symbol": symbol.upper(),
            "is_valid": is_valid,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
