<template>
  <div class="predict-view">
    <div class="container">
      <h1>Stock Price Prediction</h1>
      <p class="subtitle">Enter a stock ticker to get 30-day price predictions</p>

      <!-- Search Box -->
      <SearchBox @search="handleSearch" />

      <!-- Loading State -->
      <div v-if="loading" class="loading-state">
        <div class="spinner"></div>
        <p>Fetching data and generating predictions...</p>
      </div>

      <!-- Error Message -->
      <div v-if="error" class="error-banner">
        <span>❌</span>
        <div>
          <strong>Error</strong>
          <p>{{ error }}</p>
        </div>
        <button @click="error = ''" class="close-btn">✕</button>
      </div>

      <!-- Prediction Results -->
      <div v-if="predictions.length > 0" class="predictions-list">
        <div class="results-header">
          <h2>Predictions ({{ predictions.length }})</h2>
          <button @click="clearAll" class="btn-clear">Clear All</button>
        </div>

        <PredictionCard
          v-for="prediction in predictions"
          :key="prediction.symbol"
          :prediction="prediction"
          @remove="removePrediction(prediction.symbol)"
        />
      </div>

      <!-- Empty State -->
      <div v-else-if="!loading" class="empty-state">
        <div class="empty-icon">📊</div>
        <h2>No Predictions Yet</h2>
        <p>Search for a stock symbol above to get started!</p>
        <div class="popular-stocks">
          <p>Popular stocks to try:</p>
          <div class="stock-tags">
            <button
              v-for="stock in ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']"
              :key="stock"
              @click="searchStock(stock)"
              class="stock-tag"
            >
              {{ stock }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue';
import SearchBox from '../components/SearchBox.vue';
import PredictionCard from '../components/PredictionCard.vue';
import { stockAPI } from '../services/api';

export default {
  name: 'PredictView',
  components: {
    SearchBox,
    PredictionCard,
  },
  setup() {
    const predictions = ref([]);
    const loading = ref(false);
    const error = ref('');

    const handleSearch = async (symbol) => {
      // Check if already predicting
      if (predictions.value.some(p => p.symbol === symbol)) {
        error.value = `${symbol} is already in the list`;
        return;
      }

      loading.value = true;
      error.value = '';

      try {
        const prediction = await stockAPI.getPrediction(symbol, 30);
        predictions.value.unshift(prediction);
      } catch (err) {
        error.value = err.message || 'Failed to get prediction. Please check the symbol and try again.';
      } finally {
        loading.value = false;
      }
    };

    const searchStock = (symbol) => {
      handleSearch(symbol);
    };

    const removePrediction = (symbol) => {
      predictions.value = predictions.value.filter(p => p.symbol !== symbol);
    };

    const clearAll = () => {
      if (confirm('Are you sure you want to clear all predictions?')) {
        predictions.value = [];
      }
    };

    return {
      predictions,
      loading,
      error,
      handleSearch,
      searchStock,
      removePrediction,
      clearAll,
    };
  },
};
</script>

<style scoped>
.predict-view {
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
  font-size: 2.5rem;
}

.subtitle {
  text-align: center;
  color: #666;
  margin-bottom: 2rem;
  font-size: 1.1rem;
}

.loading-state {
  text-align: center;
  padding: 3rem 2rem;
  background: white;
  border-radius: 12px;
  margin: 2rem 0;
}

.spinner {
  display: inline-block;
  width: 50px;
  height: 50px;
  border: 4px solid #667eea;
  border-top: 4px solid transparent;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
  margin-bottom: 1rem;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.loading-state p {
  color: #666;
  margin-top: 1rem;
  font-weight: 500;
}

.error-banner {
  background: #ffe0e0;
  border: 1px solid #ff6b6b;
  border-radius: 8px;
  padding: 1.5rem;
  margin-bottom: 2rem;
  display: flex;
  align-items: center;
  gap: 1rem;
  animation: slideIn 0.3s ease;
}

.error-banner span {
  font-size: 1.5rem;
}

.error-banner strong {
  color: #ff6b6b;
  display: block;
  margin-bottom: 0.25rem;
}

.error-banner p {
  color: #d32f2f;
  margin: 0;
}

.close-btn {
  background: none;
  border: none;
  font-size: 1.5rem;
  cursor: pointer;
  color: #ff6b6b;
  margin-left: auto;
}

.results-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.results-header h2 {
  color: #333;
}

.btn-clear {
  background: #ff6b6b;
  color: white;
  border: none;
  padding: 0.6rem 1.2rem;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s ease;
}

.btn-clear:hover {
  background: #ee5a52;
}

.empty-state {
  text-align: center;
  padding: 3rem 2rem;
  background: white;
  border-radius: 12px;
  margin: 2rem 0;
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.empty-state h2 {
  color: #333;
  margin-bottom: 0.5rem;
}

.empty-state p {
  color: #666;
  margin-bottom: 2rem;
}

.popular-stocks {
  margin-top: 2rem;
  padding-top: 2rem;
  border-top: 1px solid #ddd;
}

.popular-stocks p {
  color: #666;
  margin-bottom: 1rem;
}

.stock-tags {
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
}

.stock-tag {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 0.6rem 1.2rem;
  border-radius: 20px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s ease;
}

.stock-tag:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
}

[data-theme='dark'] .predict-view {
  background: #1a1a1a;
}

[data-theme='dark'] h1,
[data-theme='dark'] .results-header h2,
[data-theme='dark'] .empty-state h2 {
  color: #ddd;
}

[data-theme='dark'] .subtitle,
[data-theme='dark'] .empty-state p,
[data-theme='dark'] .loading-state p {
  color: #aaa;
}

[data-theme='dark'] .loading-state,
[data-theme='dark'] .empty-state {
  background: #222;
}

@media (max-width: 768px) {
  h1 {
    font-size: 1.8rem;
  }

  .results-header {
    flex-direction: column;
    gap: 1rem;
  }

  .btn-clear {
    width: 100%;
  }
}
</style>
