const fetch = require('node-fetch');

/**
 * Fetches historical stock data from Yahoo Finance (unofficial API).
 * Returns OHLCV data for a given symbol and number of days.
 */
async function getStockData(symbol, days = 100) {
  const period2 = Math.floor(Date.now() / 1000);
  const period1 = period2 - days * 24 * 60 * 60;

  const url = `https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(symbol)}?period1=${period1}&period2=${period2}&interval=1d`;

  const response = await fetch(url, {
    headers: {
      'User-Agent': 'Mozilla/5.0',
    },
  });

  if (!response.ok) {
    throw new Error(`Failed to fetch data for ${symbol}: ${response.statusText}`);
  }

  const json = await response.json();
  const result = json?.chart?.result?.[0];

  if (!result) {
    throw new Error(`No data found for symbol: ${symbol}`);
  }

  const timestamps = result.timestamp || [];
  const quote = result.indicators.quote[0];

  const dates = timestamps.map((ts) => new Date(ts * 1000).toISOString().split('T')[0]);
  const closes = quote.close.map((v) => (v !== null ? parseFloat(v.toFixed(2)) : null));
  const highs  = quote.high.map((v)  => (v !== null ? parseFloat(v.toFixed(2)) : null));
  const lows   = quote.low.map((v)   => (v !== null ? parseFloat(v.toFixed(2)) : null));
  const opens  = quote.open.map((v)  => (v !== null ? parseFloat(v.toFixed(2)) : null));
  const volumes = quote.volume.map((v) => (v !== null ? parseInt(v) : null));

  // Filter out null entries
  const valid = dates.map((d, i) => ({
    date: d,
    close: closes[i],
    high: highs[i],
    low: lows[i],
    open: opens[i],
    volume: volumes[i],
  })).filter((e) => e.close !== null);

  return {
    symbol: symbol.toUpperCase(),
    dates:   valid.map((e) => e.date),
    closes:  valid.map((e) => e.close),
    highs:   valid.map((e) => e.high),
    lows:    valid.map((e) => e.low),
    opens:   valid.map((e) => e.open),
    volumes: valid.map((e) => e.volume),
    currentPrice: valid[valid.length - 1]?.close || 0,
    lastUpdated: new Date().toISOString(),
  };
}

/**
 * Searches for stock symbols via Yahoo Finance autocomplete.
 */
async function searchSymbols(keywords) {
  const url = `https://query1.finance.yahoo.com/v1/finance/search?q=${encodeURIComponent(keywords)}&lang=en-US&region=US&quotesCount=8&newsCount=0`;

  const response = await fetch(url, {
    headers: { 'User-Agent': 'Mozilla/5.0' },
  });

  if (!response.ok) throw new Error('Symbol search failed');

  const json = await response.json();
  const quotes = json?.quotes || [];

  return quotes
    .filter((q) => q.symbol && q.shortname)
    .map((q) => ({
      symbol: q.symbol,
      name: q.shortname || q.longname || q.symbol,
      type: q.quoteType || 'EQUITY',
      region: q.exchDisp || 'US',
    }));
}

/**
 * Calculates technical indicators from a price array.
 */
function calcTechnicalIndicators(closes) {
  if (!closes || closes.length < 26) return null;

  const sma = (arr, period) => {
    if (arr.length < period) return null;
    const slice = arr.slice(-period);
    return parseFloat((slice.reduce((a, b) => a + b, 0) / period).toFixed(2));
  };

  const ema = (arr, period) => {
    if (arr.length < period) return null;
    const k = 2 / (period + 1);
    let emaNow = arr.slice(0, period).reduce((a, b) => a + b, 0) / period;
    for (let i = period; i < arr.length; i++) {
      emaNow = arr[i] * k + emaNow * (1 - k);
    }
    return parseFloat(emaNow.toFixed(2));
  };

  const rsi = (arr, period = 14) => {
    if (arr.length < period + 1) return null;
    let gains = 0, losses = 0;
    for (let i = arr.length - period; i < arr.length; i++) {
      const diff = arr[i] - arr[i - 1];
      if (diff >= 0) gains += diff;
      else losses -= diff;
    }
    const avgGain = gains / period;
    const avgLoss = losses / period;
    if (avgLoss === 0) return 100;
    const rs = avgGain / avgLoss;
    return parseFloat((100 - 100 / (1 + rs)).toFixed(2));
  };

  const sma20  = sma(closes, 20);
  const sma50  = sma(closes, 50);
  const ema12  = ema(closes, 12);
  const ema26  = ema(closes, 26);
  const macd   = ema12 && ema26 ? parseFloat((ema12 - ema26).toFixed(2)) : null;
  const rsiVal = rsi(closes);

  // Volatility = std deviation of last 20 daily returns
  const returns = closes.slice(-21).map((p, i, arr) => i === 0 ? 0 : (p - arr[i - 1]) / arr[i - 1]);
  returns.shift();
  const meanR = returns.reduce((a, b) => a + b, 0) / returns.length;
  const variance = returns.reduce((a, b) => a + (b - meanR) ** 2, 0) / returns.length;
  const volatility = parseFloat((Math.sqrt(variance) * 100).toFixed(4));

  return {
    currentPrice: closes[closes.length - 1],
    sma20,
    sma50,
    ema12,
    ema26,
    macd,
    rsi: rsiVal,
    volatility,
  };
}

module.exports = { getStockData, searchSymbols, calcTechnicalIndicators };
