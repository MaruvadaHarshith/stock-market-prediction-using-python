import logging
import firebase_admin
from firebase_admin import credentials, db, auth, exceptions
from typing import Dict, List, Optional
from datetime import datetime

from app.config import settings

logger = logging.getLogger(__name__)

class FirebaseService:
    """Service for Firebase database and authentication operations"""
    
    def __init__(self):
        self.initialized = False
        self.init_firebase()
    
    def init_firebase(self):
        """Initialize Firebase Admin SDK"""
        try:
            if not firebase_admin._apps:
                # Use credentials from environment or default
                cred = credentials.Certificate(settings.FIREBASE_CONFIG)
                firebase_admin.initialize_app(cred, {
                    'databaseURL': settings.FIREBASE_CONFIG.get('databaseURL')
                })
                self.initialized = True
                logger.info("Firebase initialized successfully")
            else:
                self.initialized = True
                logger.info("Firebase already initialized")
        except Exception as e:
            logger.error(f"Firebase initialization failed: {e}")
            # Continue without Firebase if not critical
            self.initialized = False
    
    def save_prediction(self, user_id: str, symbol: str, prediction_data: Dict) -> bool:
        """
        Save prediction data to Firebase
        
        Args:
            user_id: User ID
            symbol: Stock symbol
            prediction_data: Prediction data with dates, prices, etc.
            
        Returns:
            True if successful, False otherwise
        """
        if not self.initialized:
            logger.warning("Firebase not initialized, skipping save")
            return False
        
        try:
            timestamp = datetime.now().isoformat()
            ref = db.reference(f'/users/{user_id}/predictions/{symbol}/{timestamp}')
            
            data = {
                **prediction_data,
                'created_at': timestamp,
                'updated_at': timestamp
            }
            
            ref.set(data)
            logger.info(f"Prediction saved for {user_id}/{symbol}")
            return True
        
        except Exception as e:
            logger.error(f"Error saving prediction: {e}")
            return False
    
    def get_user_predictions(self, user_id: str, symbol: Optional[str] = None) -> Dict:
        """
        Retrieve user's predictions from Firebase
        
        Args:
            user_id: User ID
            symbol: Optional stock symbol to filter by
            
        Returns:
            Dictionary of predictions
        """
        if not self.initialized:
            logger.warning("Firebase not initialized")
            return {}
        
        try:
            if symbol:
                ref = db.reference(f'/users/{user_id}/predictions/{symbol}')
            else:
                ref = db.reference(f'/users/{user_id}/predictions')
            
            data = ref.get()
            return data.val() if data and data.exists() else {}
        
        except Exception as e:
            logger.error(f"Error retrieving predictions: {e}")
            return {}
    
    def save_stock_analysis(self, symbol: str, analysis_data: Dict) -> bool:
        """
        Save stock analysis to Firebase public data
        
        Args:
            symbol: Stock symbol
            analysis_data: Technical analysis data
            
        Returns:
            True if successful, False otherwise
        """
        if not self.initialized:
            logger.warning("Firebase not initialized, skipping save")
            return False
        
        try:
            timestamp = datetime.now().isoformat()
            ref = db.reference(f'/stocks/{symbol}/analysis/{timestamp}')
            
            data = {
                **analysis_data,
                'updated_at': timestamp
            }
            
            ref.set(data)
            logger.info(f"Analysis saved for {symbol}")
            return True
        
        except Exception as e:
            logger.error(f"Error saving analysis: {e}")
            return False
    
    def get_stock_analysis(self, symbol: str) -> Dict:
        """
        Get latest stock analysis
        
        Args:
            symbol: Stock symbol
            
        Returns:
            Latest analysis data
        """
        if not self.initialized:
            logger.warning("Firebase not initialized")
            return {}
        
        try:
            ref = db.reference(f'/stocks/{symbol}/analysis')
            data = ref.order_by_child('updated_at').limit_to_last(1).get()
            
            if data and data.exists():
                # Get the first (and only) item
                analysis = next(iter(data.val().values())) if data.val() else {}
                return analysis
            return {}
        
        except Exception as e:
            logger.error(f"Error retrieving analysis: {e}")
            return {}
    
    def save_user_watchlist(self, user_id: str, watchlist: List[str]) -> bool:
        """
        Save user's watchlist
        
        Args:
            user_id: User ID
            watchlist: List of stock symbols
            
        Returns:
            True if successful, False otherwise
        """
        if not self.initialized:
            logger.warning("Firebase not initialized")
            return False
        
        try:
            ref = db.reference(f'/users/{user_id}/watchlist')
            ref.set({
                'symbols': watchlist,
                'updated_at': datetime.now().isoformat()
            })
            logger.info(f"Watchlist saved for {user_id}")
            return True
        
        except Exception as e:
            logger.error(f"Error saving watchlist: {e}")
            return False
    
    def get_user_watchlist(self, user_id: str) -> List[str]:
        """
        Get user's watchlist
        
        Args:
            user_id: User ID
            
        Returns:
            List of stock symbols
        """
        if not self.initialized:
            logger.warning("Firebase not initialized")
            return []
        
        try:
            ref = db.reference(f'/users/{user_id}/watchlist')
            data = ref.get()
            if data and data.exists():
                return data.val().get('symbols', [])
            return []
        
        except Exception as e:
            logger.error(f"Error retrieving watchlist: {e}")
            return []
    
    def log_api_usage(self, user_id: str, endpoint: str, status_code: int) -> bool:
        """
        Log API usage for analytics
        
        Args:
            user_id: User ID
            endpoint: API endpoint
            status_code: HTTP status code
            
        Returns:
            True if successful, False otherwise
        """
        if not self.initialized:
            return False
        
        try:
            timestamp = datetime.now().isoformat()
            ref = db.reference(f'/analytics/usage/{timestamp}')
            ref.set({
                'user_id': user_id,
                'endpoint': endpoint,
                'status_code': status_code
            })
            return True
        
        except Exception as e:
            logger.error(f"Error logging usage: {e}")
            return False

# Initialize Firebase service as singleton
firebase_service = FirebaseService()
