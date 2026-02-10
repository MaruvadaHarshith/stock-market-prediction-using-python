<template>
  <div class="prediction-card">
    <div class="card-header">
      <h2>{{ prediction.symbol }}</h2>
      <span class="price-badge">${{ prediction.current_price.toFixed(2) }}</span>
    </div>

    <div class="card-body">
      <!-- Chart -->
      <div class="chart-container">
        <canvas ref="chartCanvas"></canvas>
      </div>

      <!-- Technical Indicators -->
      <div class="indicators-grid" v-if="prediction.technical_indicators">
        <div class="indicator">
          <span class="indicator-label">SMA 20</span>
          <span class="indicator-value">${{ prediction.technical_indicators.sma_20?.toFixed(2) }}</span>
        </div>
        <div class="indicator">
          <span class="indicator-label">SMA 50</span>
          <span class="indicator-value">${{ prediction.technical_indicators.sma_50?.toFixed(2) }}</span>
        </div>
        <div class="indicator">
          <span class="indicator-label">RSI</span>
          <span class="indicator-value">{{ prediction.technical_indicators.rsi?.toFixed(0) }}</span>
        </div>
        <div class="indicator">
          <span class="indicator-label">Volatility</span>
          <span class="indicator-value">{{ (prediction.technical_indicators.volatility * 100)?.toFixed(2) }}%</span>
        </div>
      </div>

      <!-- Prediction Details -->
      <div class="prediction-details">
        <p>
          <strong>Prediction Accuracy:</strong>
          <span v-if="prediction.prediction_accuracy">
            {{ (prediction.prediction_accuracy * 100).toFixed(1) }}%
          </span>
          <span v-else>N/A</span>
        </p>
        <p>
          <strong>Prediction Period:</strong> {{ prediction.dates.length }} days
        </p>
        <p>
          <strong>Average Predicted Price:</strong>
          ${{ averagePredictedPrice.toFixed(2) }}
        </p>
      </div>

      <!-- Action Buttons -->
      <div class="action-buttons">
        <button @click="downloadChart" class="btn btn-secondary">
          📥 Download Chart
        </button>
        <button @click="$emit('remove')" class="btn btn-danger">
          ✕ Remove
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted, nextTick } from 'vue';
import Chart from 'chart.js/auto';

export default {
  name: 'PredictionCard',
  props: {
    prediction: {
      type: Object,
      required: true,
    },
  },
  emits: ['remove'],
  setup(props) {
    const chartCanvas = ref(null);
    let chartInstance = null;

    const averagePredictedPrice = computed(() => {
      const prices = props.prediction.predicted_prices;
      return prices.reduce((a, b) => a + b, 0) / prices.length;
    });

    const initChart = async () => {
      await nextTick();

      if (chartCanvas.value && props.prediction) {
        if (chartInstance) {
          chartInstance.destroy();
        }

        chartInstance = new Chart(chartCanvas.value, {
          type: 'line',
          data: {
            labels: props.prediction.dates,
            datasets: [
              {
                label: 'Predicted Price',
                data: props.prediction.predicted_prices,
                borderColor: '#667eea',
                backgroundColor: 'rgba(102, 126, 234, 0.1)',
                tension: 0.4,
                fill: true,
                pointRadius: 3,
                pointBackgroundColor: '#667eea',
              },
              {
                label: 'Upper Bound (Confidence)',
                data: props.prediction.predicted_prices.map(
                  (p, i) => p + props.prediction.confidence_intervals[i]
                ),
                borderColor: 'rgba(102, 126, 234, 0.3)',
                borderDash: [5, 5],
                fill: false,
              },
              {
                label: 'Lower Bound (Confidence)',
                data: props.prediction.predicted_prices.map(
                  (p, i) => p - props.prediction.confidence_intervals[i]
                ),
                borderColor: 'rgba(102, 126, 234, 0.3)',
                borderDash: [5, 5],
                fill: false,
              },
            ],
          },
          options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
              legend: {
                display: true,
                position: 'top',
              },
              title: {
                display: true,
                text: `${props.prediction.symbol} - 30 Day Prediction`,
              },
            },
            scales: {
              y: {
                title: {
                  display: true,
                  text: 'Price ($)',
                },
              },
            },
          },
        });
      }
    };

    const downloadChart = () => {
      if (chartInstance) {
        const canvas = chartInstance.canvas;
        const image = canvas.toDataURL('image/png');
        const a = document.createElement('a');
        a.href = image;
        a.download = `${props.prediction.symbol}_prediction.png`;
        a.click();
      }
    };

    onMounted(initChart);

    return {
      chartCanvas,
      averagePredictedPrice,
      downloadChart,
    };
  },
};
</script>

<style scoped>
.prediction-card {
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  margin: 1.5rem 0;
  animation: slideIn 0.3s ease;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.card-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 1.5rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header h2 {
  margin: 0;
  font-size: 1.8rem;
}

.price-badge {
  background: rgba(255, 255, 255, 0.2);
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-weight: 600;
}

.card-body {
  padding: 2rem;
}

.chart-container {
  position: relative;
  height: 400px;
  margin-bottom: 2rem;
}

.indicators-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 1rem;
  margin-bottom: 2rem;
}

.indicator {
  background: #f5f5f5;
  padding: 1rem;
  border-radius: 8px;
  text-align: center;
}

.indicator-label {
  display: block;
  font-size: 0.85rem;
  color: #666;
  margin-bottom: 0.5rem;
}

.indicator-value {
  display: block;
  font-size: 1.3rem;
  font-weight: 600;
  color: #667eea;
}

.prediction-details {
  background: #f9f9f9;
  padding: 1rem;
  border-radius: 8px;
  margin-bottom: 1.5rem;
}

.prediction-details p {
  margin: 0.5rem 0;
  color: #333;
}

.action-buttons {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.btn {
  padding: 0.7rem 1.5rem;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s ease;
}

.btn-secondary {
  background: #667eea;
  color: white;
}

.btn-secondary:hover {
  background: #5568d3;
  transform: translateY(-2px);
}

.btn-danger {
  background: #ff6b6b;
  color: white;
}

.btn-danger:hover {
  background: #ee5a52;
  transform: translateY(-2px);
}

[data-theme='dark'] .prediction-card {
  background: #222;
}

[data-theme='dark'] .card-body {
  color: #ddd;
}

[data-theme='dark'] .indicator {
  background: #333;
  color: #ddd;
}

[data-theme='dark'] .prediction-details {
  background: #333;
  color: #ddd;
}

[data-theme='dark'] .indicator-label {
  color: #aaa;
}

@media (max-width: 768px) {
  .card-header {
    flex-direction: column;
    gap: 1rem;
  }

  .chart-container {
    height: 300px;
  }

  .indicators-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>
