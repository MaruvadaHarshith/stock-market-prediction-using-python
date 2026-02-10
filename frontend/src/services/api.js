const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const fetchAPI = async (endpoint, options = {}) => {
  const url = `${API_BASE_URL}${endpoint}`;
  try {
    const response = await fetch(url, {
      headers: {
        'Content-Type': 'application/json',
      },
      ...options,
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'API request failed');
    }

    return await response.json();
  } catch (error) {
    console.error('API Error:', error);
    throw error;
  }
};

export const stockAPI = {
  // Stock Data
  getStockData: (symbol, days = 100) =>
    fetchAPI(`/api/stocks/data/${symbol}?days=${days}`),

  getCurrentPrice: (symbol) =>
    fetchAPI(`/api/stocks/price/${symbol}`),

  getTechnicalIndicators: (symbol) =>
    fetchAPI(`/api/stocks/indicators/${symbol}`),

  searchSymbols: (keywords) =>
    fetchAPI(`/api/stocks/search?keywords=${keywords}`),

  validateSymbol: (symbol) =>
    fetchAPI(`/api/stocks/validate/${symbol}`),

  getWatchlist: (userId) =>
    fetchAPI(`/api/stocks/watchlist/${userId}`),

  updateWatchlist: (userId, symbols) =>
    fetchAPI(`/api/stocks/watchlist/${userId}`, {
      method: 'POST',
      body: JSON.stringify({ symbols }),
    }),

  // Predictions
  getPrediction: (symbol, days = 30) =>
    fetchAPI(`/api/predictions/predict`, {
      method: 'POST',
      body: JSON.stringify({ symbol, days }),
    }),

  quickPredict: (symbol, days = 30) =>
    fetchAPI(`/api/predictions/predict?symbol=${symbol}&days=${days}`, {
      method: 'POST',
      body: JSON.stringify({ symbol, days }),
    }),

  trainModel: (symbol, epochs = 50, batchSize = 32) =>
    fetchAPI('/api/predictions/train', {
      method: 'POST',
      body: JSON.stringify({ symbol, epochs, batch_size: batchSize }),
    }),

  getModelInfo: () =>
    fetchAPI('/api/predictions/model-info'),

  // Health Check
  healthCheck: () =>
    fetchAPI('/health'),
};
