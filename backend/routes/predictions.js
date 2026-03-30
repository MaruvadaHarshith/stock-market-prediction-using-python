const express = require('express');
const router = express.Router();
const { getStockData, calcTechnicalIndicators } = require('../services/stockService');
const { predictPrices } = require('../services/predictionService');
const Prediction = require('../models/Prediction');
const { isDbConnected } = require('../db');

// @route   POST /api/predictions/predict
// @desc    Generate a stock prediction and save it to MongoDB
router.post('/predict', async (req, res) => {
  try {
    const { symbol, days = 30 } = req.body;
    if (!symbol) return res.status(400).json({ error: 'Symbol is required' });

    // 1. Fetch historical data & technical indicators
    const data = await getStockData(symbol, 120);
    const indicators = calcTechnicalIndicators(data.closes);
    
    // 2. Generate Prediction using JavaScript logic
    const { predictedPrices, futureDates, confidence } = predictPrices(data.closes, days);

    const predictionData = {
      symbol: symbol.toUpperCase(),
      currentPrice: data.currentPrice,
      dates: futureDates,
      predictedPrices,
      confidence,
      technicalIndicators: indicators,
    };

    // 3. Save to MongoDB (if connected)
    if (isDbConnected()) {
      await Prediction.create(predictionData);
    }

    res.json(predictionData);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// @route   GET /api/predictions/history
// @desc    Get recently saved predictions from DB
router.get('/history', async (req, res) => {
  if (!isDbConnected()) return res.json({ history: [] });

  try {
    const history = await Prediction.find().sort({ createdAt: -1 }).limit(10);
    res.json({ history });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

module.exports = router;
