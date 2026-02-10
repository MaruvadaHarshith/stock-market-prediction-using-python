import numpy as np
import joblib
import logging
from pathlib import Path
from typing import Tuple, List
from datetime import datetime, timedelta
import os

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.optimizers import Adam
from sklearn.preprocessing import MinMaxScaler

logger = logging.getLogger(__name__)

class LSTMPredictor:
    """LSTM-based stock price prediction model"""
    
    def __init__(self, sequence_length: int = 60, prediction_days: int = 30):
        self.sequence_length = sequence_length
        self.prediction_days = prediction_days
        self.scaler = MinMaxScaler(feature_range=(0, 1))
        self.model = None
        self.is_trained = False
        self.model_path = Path(__file__).parent.parent / "models" / "lstm_model.h5"
        self.scaler_path = Path(__file__).parent.parent / "models" / "scaler.pkl"
        
        # Create models directory if it doesn't exist
        self.model_path.parent.mkdir(parents=True, exist_ok=True)
        
        self._load_or_create_model()
    
    def _load_or_create_model(self):
        """Load existing model or create a new one"""
        if self.model_path.exists() and self.scaler_path.exists():
            try:
                self.model = tf.keras.models.load_model(str(self.model_path))
                self.scaler = joblib.load(str(self.scaler_path))
                self.is_trained = True
                logger.info("Model loaded from disk")
            except Exception as e:
                logger.warning(f"Failed to load model: {e}. Creating new model.")
                self._build_model()
        else:
            self._build_model()
    
    def _build_model(self):
        """Build LSTM neural network architecture"""
        self.model = Sequential([
            LSTM(units=50, return_sequences=True, input_shape=(self.sequence_length, 1)),
            Dropout(0.2),
            LSTM(units=50, return_sequences=True),
            Dropout(0.2),
            LSTM(units=50),
            Dropout(0.2),
            Dense(units=1)
        ])
        
        self.model.compile(optimizer=Adam(learning_rate=0.001), loss='mean_squared_error')
        logger.info("New LSTM model created")
    
    def prepare_data(self, data: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """
        Prepare data for LSTM model training
        
        Args:
            data: Array of closing prices
            
        Returns:
            X, y arrays for training
        """
        # Reshape and scale data
        scaled_data = self.scaler.fit_transform(data.reshape(-1, 1))
        
        x_train = []
        y_train = []
        
        for i in range(self.sequence_length, len(scaled_data)):
            x_train.append(scaled_data[i - self.sequence_length:i, 0])
            y_train.append(scaled_data[i, 0])
        
        return np.array(x_train), np.array(y_train)
    
    def train(self, data: np.ndarray, epochs: int = 50, batch_size: int = 32) -> dict:
        """
        Train the LSTM model
        
        Args:
            data: Array of historical closing prices
            epochs: Number of training epochs
            batch_size: Training batch size
            
        Returns:
            Training history dictionary
        """
        try:
            x_train, y_train = self.prepare_data(data)
            
            if len(x_train) == 0:
                raise ValueError("Insufficient data for training")
            
            # Reshape for LSTM [samples, time steps, features]
            x_train = x_train.reshape(x_train.shape[0], x_train.shape[1], 1)
            
            history = self.model.fit(
                x_train, y_train,
                epochs=epochs,
                batch_size=batch_size,
                verbose=0
            )
            
            self.is_trained = True
            
            # Save model
            self._save_model()
            
            logger.info(f"Model trained successfully with {len(x_train)} samples")
            
            return {
                "loss": float(history.history['loss'][-1]),
                "epochs": epochs,
                "samples": len(x_train)
            }
        
        except Exception as e:
            logger.error(f"Training error: {e}")
            raise
    
    def predict(self, data: np.ndarray, days: int = None) -> Tuple[np.ndarray, np.ndarray]:
        """
        Predict future stock prices
        
        Args:
            data: Historical price data for context
            days: Number of days to predict (uses self.prediction_days if None)
            
        Returns:
            Predicted prices and confidence intervals
        """
        if not self.is_trained:
            raise ValueError("Model must be trained before making predictions")
        
        days = days or self.prediction_days
        
        # Scale the input data
        scaled_data = self.scaler.transform(data.reshape(-1, 1))
        
        # Use last sequence_length points as initial input
        last_sequence = scaled_data[-self.sequence_length:].reshape(1, self.sequence_length, 1)
        
        predictions = []
        current_sequence = last_sequence.copy()
        
        for _ in range(days):
            # Predict next value
            next_pred = self.model.predict(current_sequence, verbose=0)
            predictions.append(next_pred[0, 0])
            
            # Update sequence for next prediction
            current_sequence = np.append(current_sequence[:, 1:, :], 
                                        next_pred.reshape(1, 1, 1), axis=1)
        
        # Inverse scale predictions
        predictions = np.array(predictions).reshape(-1, 1)
        predictions_unscaled = self.scaler.inverse_transform(predictions)
        
        # Calculate confidence intervals (simple approach)
        confidence_interval = predictions_unscaled * 0.1  # 10% uncertainty
        
        return predictions_unscaled.flatten(), confidence_interval.flatten()
    
    def _save_model(self):
        """Save model and scaler to disk"""
        try:
            self.model.save(str(self.model_path))
            joblib.dump(self.scaler, str(self.scaler_path))
            logger.info("Model saved to disk")
        except Exception as e:
            logger.error(f"Failed to save model: {e}")
    
    def get_model_info(self) -> dict:
        """Get model metadata"""
        return {
            "is_trained": self.is_trained,
            "sequence_length": self.sequence_length,
            "prediction_days": self.prediction_days,
            "model_type": "LSTM",
            "created_at": datetime.fromtimestamp(
                self.model_path.stat().st_mtime if self.model_path.exists() else 0
            ).isoformat()
        }
