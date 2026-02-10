<template>
  <div class="analyze-view">
    <div class="container">
      <h1>Stock Analysis</h1>
      <p class="subtitle">Deep dive into technical indicators and market analysis</p>

      <SearchBox @search="handleSearch" />

      <div v-if="loading" class="loading-state">
        <div class="spinner"></div>
        <p>Analyzing stock data...</p>
      </div>

      <div v-if="error" class="error-banner">
        ❌ {{ error }}
      </div>

      <div v-if="analysis" class="analysis-container">
        <div class="analysis-header">
          <h2>{{ currentSymbol }} - Technical Analysis</h2>
          <p>{{ analysisDate }}</p>
        </div>

        <div class="indicators-grid">
          <div class="indicator-card">
            <h3>Current Price</h3>
            <p class="value">${{ analysis.current_price?.toFixed(2) }}</p>
          </div>

          <div class="indicator-card">
            <h3>SMA 20</h3>
            <p class="value">${{ analysis.sma_20?.toFixed(2) }}</p>
            <span class="trend">{{ getTrend(analysis.current_price, analysis.sma_20) }}</span>
          </div>

          <div class="indicator-card">
            <h3>SMA 50</h3>
            <p class="value">${{ analysis.sma_50?.toFixed(2) }}</p>
            <span class="trend">{{ getTrend(analysis.current_price, analysis.sma_50) }}</span>
          </div>

          <div class="indicator-card">
            <h3>RSI (14)</h3>
            <p class="value">{{ analysis.rsi?.toFixed(0) }}</p>
            <span class="rsi-status">{{ getRSIStatus(analysis.rsi) }}</span>
          </div>

          <div class="indicator-card">
            <h3>MACD</h3>
            <p class="value">{{ analysis.macd?.toFixed(4) }}</p>
            <span class="macd-signal">{{ getMACDSignal(analysis.macd) }}</span>
          </div>

          <div class="indicator-card">
            <h3>Volatility</h3>
            <p class="value">{{ (analysis.volatility * 100)?.toFixed(2) }}%</p>
            <span class="volatility-level">{{ getVolatilityLevel(analysis.volatility) }}</span>
          </div>
        </div>

        <div class="analysis-info">
          <h3>Analysis Information</h3>
          <p>
            <strong>Relative Strength Index (RSI):</strong> Measures momentum (0-100 scale).
            Below 30 = Oversold, Above 70 = Overbought
          </p>
          <p>
            <strong>MACD:</strong> Moving Average Convergence Divergence.
            Positive = Bullish, Negative = Bearish
          </p>
          <p>
            <strong>SMA:</strong> Simple Moving Average helps identify trends.
            Price above SMA = Uptrend, Below = Downtrend
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue';
import SearchBox from '../components/SearchBox.vue';
import { stockAPI } from '../services/api';

export default {
  name: 'AnalyzeView',
  components: { SearchBox },
  setup() {
    const analysis = ref(null);
    const currentSymbol = ref('');
    const loading = ref(false);
    const error = ref('');
    const analysisDate = ref('');

    const handleSearch = async (symbol) => {
      loading.value = true;
      error.value = '';

      try {
        const data = await stockAPI.getTechnicalIndicators(symbol);
        analysis.value = data;
        currentSymbol.value = symbol;
        analysisDate.value = new Date().toLocaleString();
      } catch (err) {
        error.value = err.message || 'Failed to load analysis';
        analysis.value = null;
      } finally {
        loading.value = false;
      }
    };

    const getTrend = (current, sma) => {
      if (!current || !sma) return '—';
      return current > sma ? '↑ Above' : '↓ Below';
    };

    const getRSIStatus = (rsi) => {
      if (rsi < 30) return '🔴 Oversold';
      if (rsi > 70) return '🟢 Overbought';
      return '🟡 Neutral';
    };

    const getMACDSignal = (macd) => {
      if (!macd) return '—';
      return macd > 0 ? '📈 Bullish' : '📉 Bearish';
    };

    const getVolatilityLevel = (vol) => {
      if (vol < 0.02) return 'Low';
      if (vol < 0.05) return 'Medium';
      return 'High';
    };

    return {
      analysis,
      currentSymbol,
      loading,
      error,
      analysisDate,
      handleSearch,
      getTrend,
      getRSIStatus,
      getMACDSignal,
      getVolatilityLevel,
    };
  },
};
</script>

<style scoped>
.analyze-view {
  min-height: calc(100vh - 100px);
  padding: 3rem 2rem;
  background: #f9f9f9;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
}

h1 {
  text-align: center;
  color: #333;
  margin-bottom: 0.5rem;
}

.subtitle {
  text-align: center;
  color: #666;
  margin-bottom: 2rem;
}

.loading-state {
  text-align: center;
  padding: 3rem;
  background: white;
  border-radius: 12px;
  margin: 2rem 0;
}

.spinner {
  display: inline-block;
  width: 40px;
  height: 40px;
  border: 4px solid #667eea;
  border-top: 4px solid transparent;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.error-banner {
  background: #ffe0e0;
  color: #d32f2f;
  padding: 1rem;
  border-radius: 8px;
  margin-bottom: 2rem;
}

.analysis-container {
  background: white;
  border-radius: 12px;
  padding: 2rem;
  margin-top: 2rem;
}

.analysis-header {
  border-bottom: 2px solid #667eea;
  padding-bottom: 1.5rem;
  margin-bottom: 2rem;
}

.analysis-header h2 {
  color: #333;
  margin-bottom: 0.5rem;
}

.analysis-header p {
  color: #999;
  font-size: 0.9rem;
}

.indicators-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.indicator-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 1.5rem;
  border-radius: 12px;
  text-align: center;
}

.indicator-card h3 {
  font-size: 0.9rem;
  opacity: 0.9;
  margin-bottom: 0.5rem;
}

.value {
  font-size: 1.8rem;
  font-weight: 700;
  margin: 0.5rem 0;
}

.indicator-card span {
  display: block;
  font-size: 0.85rem;
  margin-top: 0.5rem;
  opacity: 0.9;
}

.analysis-info {
  background: #f5f5f5;
  padding: 1.5rem;
  border-radius: 8px;
}

.analysis-info h3 {
  color: #333;
  margin-bottom: 1rem;
}

.analysis-info p {
  color: #666;
  margin-bottom: 0.8rem;
  line-height: 1.6;
}

[data-theme='dark'] .analyze-view {
  background: #1a1a1a;
}

[data-theme='dark'] h1 {
  color: #ddd;
}

[data-theme='dark'] .subtitle {
  color: #aaa;
}

[data-theme='dark'] .loading-state,
[data-theme='dark'] .analysis-container {
  background: #222;
}

[data-theme='dark'] .analysis-header {
  border-color: #667eea;
  color: #ddd;
}

[data-theme='dark'] .analysis-info {
  background: #333;
  color: #ddd;
}

[data-theme='dark'] .analysis-info p {
  color: #aaa;
}
</style>
