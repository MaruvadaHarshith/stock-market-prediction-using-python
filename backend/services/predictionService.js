/**
 * Prediction Service - JavaScript-based stock price prediction
 * Uses Weighted Moving Average + Linear Regression trend extrapolation.
 */

/**
 * Linear regression on price array, returns slope and intercept.
 */
function linearRegression(prices) {
  const n = prices.length;
  let sumX = 0, sumY = 0, sumXY = 0, sumX2 = 0;
  for (let i = 0; i < n; i++) {
    sumX  += i;
    sumY  += prices[i];
    sumXY += i * prices[i];
    sumX2 += i * i;
  }
  const slope     = (n * sumXY - sumX * sumY) / (n * sumX2 - sumX * sumX);
  const intercept = (sumY - slope * sumX) / n;
  return { slope, intercept };
}

/**
 * Weighted Moving Average using last `period` prices.
 */
function wma(prices, period = 10) {
  const slice = prices.slice(-period);
  let weightedSum = 0, totalWeight = 0;
  for (let i = 0; i < slice.length; i++) {
    const weight = i + 1;
    weightedSum  += slice[i] * weight;
    totalWeight  += weight;
  }
  return weightedSum / totalWeight;
}

/**
 * Predicts `days` future prices using a blend of:
 * - Linear Regression trend
 * - Weighted Moving Average momentum
 * Returns { predictedPrices, confidence }
 */
function predictPrices(closes, days = 30) {
  if (!closes || closes.length < 20) {
    throw new Error('Insufficient data for prediction (need >= 20 data points)');
  }

  const { slope, intercept } = linearRegression(closes);
  const currentWMA = wma(closes, Math.min(10, closes.length));
  const lastIdx = closes.length - 1;
  const lastPrice = closes[lastIdx];

  // Blend weight: 60% trend, 40% momentum
  const predictedPrices = [];
  for (let i = 1; i <= days; i++) {
    const trendPrice    = intercept + slope * (lastIdx + i);
    const momentumBlend = currentWMA + slope * i;            // WMA + trend direction
    const blended       = 0.6 * trendPrice + 0.4 * momentumBlend;

    // Add small random noise (±0.5% of last price) for realism
    const noise = lastPrice * 0.005 * (Math.random() * 2 - 1);
    predictedPrices.push(parseFloat((blended + noise).toFixed(2)));
  }

  // Confidence: inversely proportional to recent volatility
  const recent = closes.slice(-20);
  const returns = recent.map((p, i) => i === 0 ? 0 : Math.abs((p - recent[i - 1]) / recent[i - 1]));
  returns.shift();
  const avgVolatility = returns.reduce((a, b) => a + b, 0) / returns.length;
  const confidence = parseFloat(Math.max(40, Math.min(95, (1 - avgVolatility * 10) * 100)).toFixed(1));

  // Generate future dates (skip weekends)
  const futureDates = [];
  const lastDate = new Date();
  let count = 0;
  let cursor = new Date(lastDate);
  while (count < days) {
    cursor.setDate(cursor.getDate() + 1);
    const day = cursor.getDay();
    if (day !== 0 && day !== 6) {   // skip Saturday=6, Sunday=0
      futureDates.push(cursor.toISOString().split('T')[0]);
      count++;
    }
  }

  return { predictedPrices, futureDates, confidence };
}

module.exports = { predictPrices };
