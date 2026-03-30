const mongoose = require('mongoose');

const PredictionSchema = new mongoose.Schema({
  symbol: { type: String, required: true, uppercase: true, trim: true },
  userId: { type: String, default: 'guest' },
  currentPrice: { type: Number, required: true },
  predictedPrices: [{ type: Number }],
  dates: [{ type: String }],
  confidence: { type: Number },
  technicalIndicators: {
    sma20: Number,
    sma50: Number,
    ema12: Number,
    ema26: Number,
    macd: Number,
    rsi: Number,
    volatility: Number,
  },
  createdAt: { type: Date, default: Date.now },
});

module.exports = mongoose.model('Prediction', PredictionSchema);
