import logging
from fastapi import APIRouter, HTTPException, BackgroundTasks, Depends
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import numpy as np

from app.models.lstm_model import LSTMPredictor
from app.services.stock_data_service import StockDataService
from app.services.firebase_service import firebase_service
from app.config import settings

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/predictions", tags=["predictions"])

# Global model instance
lstm_model = LSTMPredictor(
    sequence_length=settings.LSTM_SEQUENCE_LENGTH,
    prediction_days=settings.LSTM_PREDICTION_DAYS
)
stock_service = StockDataService()

# Request/Response Models
class PredictionRequest(BaseModel):
    symbol: str = Field(..., min_length=1, max_length=10, description="Stock ticker symbol")
    days: Optional[int] = Field(30, ge=1, le=365, description="Number of days to predict")
    
    class Config:
        example = {"symbol": "AAPL", "days": 30}

class PredictionResponse(BaseModel):
    symbol: str
    dates: List[str]
    predicted_prices: List[float]
    confidence_intervals: List[float]
    current_price: float
    technical_indicators: dict
    prediction_accuracy: Optional[float] = None
    created_at: str

class TrainingRequest(BaseModel):
    symbol: str = Field(..., min_length=1, max_length=10)
    epochs: Optional[int] = Field(50, ge=10, le=200)
    batch_size: Optional[int] = Field(32, ge=8, le=128)

class TrainingResponse(BaseModel):
    message: str
    status: str
    loss: float
    epochs: int
    samples: int
    training_time: float

@router.post("/train", response_model=TrainingResponse)
async def train_model(request: TrainingRequest, background_tasks: BackgroundTasks):
    """
    Train the LSTM model with historical stock data
    """
    try:
        # Validate stock symbol
        if not stock_service.validate_symbol(request.symbol):
            raise HTTPException(status_code=400, detail=f"Invalid stock symbol: {request.symbol}")
        
        # Fetch historical data
        logger.info(f"Fetching historical data for {request.symbol}")
        stock_data = stock_service.get_stock_data(request.symbol, days=252)  # 1 year
        
        if not stock_data["closes"] or len(stock_data["closes"]) < settings.LSTM_SEQUENCE_LENGTH:
            raise HTTPException(status_code=400, detail="Insufficient historical data for training")
        
        # Prepare data
        prices = np.array(stock_data["closes"])
        
        # Train model
        start_time = datetime.now()
        training_history = lstm_model.train(
            prices,
            epochs=request.epochs,
            batch_size=request.batch_size
        )
        training_time = (datetime.now() - start_time).total_seconds()
        
        logger.info(f"Training completed for {request.symbol} in {training_time:.2f}s")
        
        return TrainingResponse(
            message=f"Model trained successfully on {request.symbol}",
            status="success",
            loss=training_history["loss"],
            epochs=training_history["epochs"],
            samples=training_history["samples"],
            training_time=training_time
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Training error: {e}")
        raise HTTPException(status_code=500, detail=f"Training failed: {str(e)}")

@router.post("/predict", response_model=PredictionResponse)
async def predict_stock(request: PredictionRequest, background_tasks: BackgroundTasks):
    """
    Predict future stock prices using the trained LSTM model
    Auto-trains the model if not already trained
    """
    try:
        # Validate symbol
        if not stock_service.validate_symbol(request.symbol):
            raise HTTPException(status_code=400, detail=f"Invalid stock symbol: {request.symbol}")
        
        # Get historical data
        logger.info(f"Fetching data for {request.symbol}")
        stock_data = stock_service.get_stock_data(request.symbol, days=100)
        prices = np.array(stock_data["closes"])
        current_price = prices[-1]
        
        if len(prices) < settings.LSTM_SEQUENCE_LENGTH:
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient data. Need at least {settings.LSTM_SEQUENCE_LENGTH} days"
            )
        
        # Auto-train the model if not trained
        if not lstm_model.is_trained:
            logger.info(f"Model not trained. Training on {request.symbol} data...")
            lstm_model.train(prices, epochs=20, batch_size=32)
        
        # Make prediction
        logger.info(f"Making prediction for {request.symbol}")
        predicted_prices, confidence_intervals = lstm_model.predict(prices, days=request.days)
        
        # Generate future dates
        from datetime import timedelta
        last_date = datetime.fromisoformat(stock_data["dates"][-1])
        future_dates = [
            (last_date + timedelta(days=i+1)).strftime("%Y-%m-%d")
            for i in range(len(predicted_prices))
        ]
        
        # Get technical indicators
        technical_indicators = stock_service.get_technical_indicators(request.symbol)
        
        # Calculate prediction accuracy (based on recent price movement)
        if len(prices) > 10:
            recent_volatility = np.std(prices[-10:] / prices[-20:-10] - 1)
            prediction_accuracy = 1 / (1 + recent_volatility)  # Simple metric
        else:
            prediction_accuracy = None
        
        response = PredictionResponse(
            symbol=request.symbol,
            dates=future_dates,
            predicted_prices=predicted_prices.tolist(),
            confidence_intervals=confidence_intervals.tolist(),
            current_price=float(current_price),
            technical_indicators=technical_indicators,
            prediction_accuracy=prediction_accuracy,
            created_at=datetime.now().isoformat()
        )
        
        # Save to Firebase asynchronously
        background_tasks.add_task(
            firebase_service.save_prediction,
            user_id="demo_user",
            symbol=request.symbol,
            prediction_data=response.dict()
        )
        
        return response
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@router.get("/model-info")
async def get_model_info():
    """
    Get current model information and status
    """
    try:
        info = lstm_model.get_model_info()
        return {
            **info,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error getting model info: {e}")
        raise HTTPException(status_code=500, detail="Failed to get model information")

@router.get("/predict/{symbol}")
async def quick_predict(
    symbol: str,
    days: int = 30
):
    """
    Quick prediction for a stock symbol (combined fetch and predict)
    """
    try:
        request = PredictionRequest(symbol=symbol, days=days)
        return await predict_stock(request)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Quick prediction error: {e}")
        raise HTTPException(status_code=500, detail="Prediction failed")
