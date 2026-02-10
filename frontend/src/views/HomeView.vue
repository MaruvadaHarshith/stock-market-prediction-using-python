<template>
  <div class="home-view">
    <!-- Hero Section -->
    <section class="hero">
      <div class="hero-content">
        <h1>Stock Price Prediction</h1>
        <p>Powered by Advanced LSTM Neural Networks</p>
        <router-link to="/predict" class="btn btn-primary btn-large">
          Start Predicting →
        </router-link>
      </div>
    </section>

    <!-- Features Section -->
    <section class="features">
      <div class="container">
        <h2>Why Choose Stock Prophet?</h2>
        <div class="features-grid">
          <div class="feature-card">
            <span class="feature-icon">🤖</span>
            <h3>AI-Powered</h3>
            <p>Advanced LSTM neural networks trained on historical market data</p>
          </div>
          <div class="feature-card">
            <span class="feature-icon">📊</span>
            <h3>Real-Time Data</h3>
            <p>Live stock prices and comprehensive technical analysis</p>
          </div>
          <div class="feature-card">
            <span class="feature-icon">📈</span>
            <h3>Accurate Predictions</h3>
            <p>Confidence intervals and technical indicators for informed decisions</p>
          </div>
          <div class="feature-card">
            <span class="feature-icon">🔒</span>
            <h3>Secure & Fast</h3>
            <p>Enterprise-grade security with Lightning-fast API responses</p>
          </div>
        </div>
      </div>
    </section>

    <!-- How It Works Section -->
    <section class="how-it-works">
      <div class="container">
        <h2>How It Works</h2>
        <div class="steps">
          <div class="step">
            <div class="step-number">1</div>
            <h3>Enter Stock Symbol</h3>
            <p>Type any stock ticker (AAPL, GOOGL, MSFT, etc.)</p>
          </div>
          <div class="step">
            <div class="step-number">2</div>
            <h3>Fetch Historical Data</h3>
            <p>We gather the last 100 days of real stock prices</p>
          </div>
          <div class="step">
            <div class="step-number">3</div>
            <h3>AI Analysis</h3>
            <p>LSTM model analyzes patterns and predicts future prices</p>
          </div>
          <div class="step">
            <div class="step-number">4</div>
            <h3>View Results</h3>
            <p>See predictions, charts, and technical indicators</p>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Section -->
    <section class="cta">
      <div class="container">
        <h2>Ready to Predict Stock Prices?</h2>
        <p>Get started with real-time predictions and technical analysis</p>
        <router-link to="/predict" class="btn btn-primary btn-large">
          Make Your First Prediction
        </router-link>
      </div>
    </section>
  </div>
</template>

<script>
export default {
  name: 'HomeView',
};
</script>

<style scoped>
.home-view {
  animation: fadeIn 0.5s ease;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

.hero {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 6rem 2rem;
  text-align: center;
}

.hero-content h1 {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.hero-content p {
  font-size: 1.3rem;
  margin-bottom: 2rem;
  opacity: 0.95;
}

.btn-primary {
  background: white;
  color: #667eea;
  padding: 1rem 2.5rem;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  text-decoration: none;
  display: inline-block;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  transform: translateY(-3px);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.15);
}

.btn-large {
  font-size: 1.1rem;
  padding: 1.2rem 3rem;
}

.features {
  padding: 4rem 2rem;
  background: #f9f9f9;
}

.features h2 {
  text-align: center;
  font-size: 2.2rem;
  margin-bottom: 3rem;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 2rem;
}

.feature-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  text-align: center;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-5px);
}

.feature-icon {
  font-size: 3rem;
  display: block;
  margin-bottom: 1rem;
}

.feature-card h3 {
  margin: 1rem 0;
  color: #333;
}

.feature-card p {
  color: #666;
  line-height: 1.6;
}

.how-it-works {
  padding: 4rem 2rem;
}

.how-it-works h2 {
  text-align: center;
  font-size: 2.2rem;
  margin-bottom: 3rem;
}

.steps {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 2rem;
  max-width: 1000px;
  margin: 0 auto;
}

.step {
  text-align: center;
}

.step-number {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 50px;
  height: 50px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 50%;
  font-weight: 700;
  font-size: 1.5rem;
  margin: 0 auto 1rem;
}

.step h3 {
  color: #333;
  margin-bottom: 0.5rem;
}

.step p {
  color: #666;
}

.cta {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 4rem 2rem;
  text-align: center;
}

.cta h2 {
  font-size: 2rem;
  margin-bottom: 1rem;
}

.cta p {
  font-size: 1.1rem;
  margin-bottom: 2rem;
  opacity: 0.95;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
}

[data-theme='dark'] .features {
  background: #1a1a1a;
}

[data-theme='dark'] .feature-card {
  background: #222;
  color: #ddd;
}

[data-theme='dark'] .feature-card h3,
[data-theme='dark'] .step h3,
[data-theme='dark'] .how-it-works h2,
[data-theme='dark'] .features h2 {
  color: #ddd;
}

[data-theme='dark'] .feature-card p,
[data-theme='dark'] .step p {
  color: #aaa;
}

@media (max-width: 768px) {
  .hero-content h1 {
    font-size: 2rem;
  }

  .hero-content p {
    font-size: 1rem;
  }

  .features h2,
  .how-it-works h2,
  .cta h2 {
    font-size: 1.5rem;
  }
}
</style>
