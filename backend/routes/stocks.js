const express = require('express');
const router = express.Router();
const { getStockData, searchSymbols, calcTechnicalIndicators } = require('../services/stockService');
const Watchlist = require('../models/Watchlist');
const { isDbConnected } = require('../db');

// @route   GET /api/stocks/data/:symbol
// @desc    Get historical OHLCV data for a symbol
router.get('/data/:symbol', async (req, res) => {
  try {
    const symbol = req.params.symbol.toUpperCase();
    const days = parseInt(req.query.days) || 100;
    const data = await getStockData(symbol, days);
    res.json(data);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// @route   GET /api/stocks/price/:symbol
// @desc    Get current price and last updated time
router.get('/price/:symbol', async (req, res) => {
  try {
    const symbol = req.params.symbol.toUpperCase();
    const data = await getStockData(symbol, 2); // shortest interval to get latest
    res.json({
      symbol,
      currentPrice: data.currentPrice,
      timestamp: data.lastUpdated,
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// @route   GET /api/stocks/indicators/:symbol
// @desc    Calculate technical indicators for a symbol
router.get('/indicators/:symbol', async (req, res) => {
  try {
    const symbol = req.params.symbol.toUpperCase();
    const data = await getStockData(symbol, 100);
    const indicators = calcTechnicalIndicators(data.closes);
    
    if (!indicators) {
      return res.status(400).json({ error: 'Not enough data to calculate indicators' });
    }

    res.json({ symbol, ...indicators });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// @route   GET /api/stocks/search
// @desc    Search for stock ticker symbols
router.get('/search', async (req, res) => {
  try {
    const keywords = req.query.keywords;
    if (!keywords) return res.status(400).json({ error: 'Keywords required' });

    const results = await searchSymbols(keywords);
    res.json({ results });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// --- Watchlist Endpoints ---

router.get('/watchlist', async (req, res) => {
  if (!isDbConnected()) return res.json({ symbols: [] });

  try {
    let w = await Watchlist.findOne({ userId: 'guest' });
    if (!w) w = await Watchlist.create({ userId: 'guest', symbols: [] });
    res.json(w);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

router.post('/watchlist', async (req, res) => {
  if (!isDbConnected()) return res.status(200).json({ message: 'DB offline, ignored' });

  try {
    const { symbol } = req.body;
    let w = await Watchlist.findOne({ userId: 'guest' });
    if (!w) w = new Watchlist({ userId: 'guest', symbols: [] });

    const up = symbol.toUpperCase();
    if (!w.symbols.includes(up)) {
      w.symbols.push(up);
      await w.save();
    }
    res.json(w);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

router.delete('/watchlist/:symbol', async (req, res) => {
  if (!isDbConnected()) return res.status(200).json({ message: 'DB offline, ignored' });

  try {
    const symbol = req.params.symbol.toUpperCase();
    const w = await Watchlist.findOne({ userId: 'guest' });
    if (w) {
      w.symbols = w.symbols.filter(s => s !== symbol);
      await w.save();
    }
    res.json({ success: true, watchlist: w });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

module.exports = router;
