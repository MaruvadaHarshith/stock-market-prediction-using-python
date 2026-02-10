<template>
  <div class="about-view">
    <div class="container">
      <h1>About Stock Prophet</h1>

      <section class="about-section">
        <h2>What is Stock Prophet?</h2>
        <p>
          Stock Prophet is an advanced machine learning application that uses Long Short-Term Memory
          (LSTM) neural networks to predict future stock prices. Our AI model analyzes historical
          market data to identify patterns and trends, providing you with accurate predictions and
          comprehensive technical analysis.
        </p>
      </section>

      <section class="about-section">
        <h2>How Our Model Works</h2>
        <div class="tech-stack">
          <div class="tech-item">
            <h3>🤖 LSTM Neural Network</h3>
            <p>
              Our model uses advanced deep learning architecture (LSTM) that can capture long-term
              dependencies in time series data, making it ideal for stock price prediction.
            </p>
          </div>

          <div class="tech-item">
            <h3>📊 Real-Time Data</h3>
            <p>
              We integrate with Alpha Vantage financial data API to fetch real-time and historical
              stock prices, ensuring our predictions are based on the most current data available.
            </p>
          </div>

          <div class="tech-item">
            <h3>📈 Technical Indicators</h3>
            <p>
              Our analysis includes SMA, EMA, RSI, MACD, and volatility metrics to provide
              comprehensive market insights alongside price predictions.
            </p>
          </div>

          <div class="tech-item">
            <h3>☁️ Cloud Ready</h3>
            <p>
              Built with production-grade architecture, fully containerized with Docker, and
              deployable to any cloud platform (AWS, GCP, Azure).
            </p>
          </div>
        </div>
      </section>

      <section class="about-section">
        <h2>Technology Stack</h2>
        <div class="tech-grid">
          <div class="tech-box">
            <h4>Frontend</h4>
            <ul>
              <li>Vue.js 3 (Composition API)</li>
              <li>Chart.js for visualizations</li>
              <li>Responsive Design</li>
              <li>Dark Mode Support</li>
            </ul>
          </div>

          <div class="tech-box">
            <h4>Backend</h4>
            <ul>
              <li>FastAPI (Python)</li>
              <li>TensorFlow & Keras</li>
              <li>Scikit-learn</li>
              <li>RESTful API Design</li>
            </ul>
          </div>

          <div class="tech-box">
            <h4>Data & Storage</h4>
            <ul>
              <li>Firebase Database</li>
              <li>Alpha Vantage API</li>
              <li>NumPy & Pandas</li>
              <li>Real-time Updates</li>
            </ul>
          </div>

          <div class="tech-box">
            <h4>Deployment</h4>
            <ul>
              <li>Docker & Docker Compose</li>
              <li>Production WSGI Server</li>
              <li>API Documentation</li>
              <li>Health Monitoring</li>
            </ul>
          </div>
        </div>
      </section>

      <section class="about-section">
        <h2>Features</h2>
        <div class="features-list">
          <div class="feature">
            <span class="feature-icon">✓</span>
            <span>Real-time stock price predictions</span>
          </div>
          <div class="feature">
            <span class="feature-icon">✓</span>
            <span>30-day forward predictions with confidence intervals</span>
          </div>
          <div class="feature">
            <span class="feature-icon">✓</span>
            <span>Comprehensive technical analysis</span>
          </div>
          <div class="feature">
            <span class="feature-icon">✓</span>
            <span>Interactive charts and visualizations</span>
          </div>
          <div class="feature">
            <span class="feature-icon">✓</span>
            <span>Stock symbol search and validation</span>
          </div>
          <div class="feature">
            <span class="feature-icon">✓</span>
            <span>Watchlist management</span>
          </div>
          <div class="feature">
            <span class="feature-icon">✓</span>
            <span>Beautiful, responsive UI</span>
          </div>
          <div class="feature">
            <span class="feature-icon">✓</span>
            <span>Dark mode support</span>
          </div>
        </div>
      </section>

      <section class="about-section">
        <h2>Disclaimer</h2>
        <div class="disclaimer-box">
          <p>
            <strong>Important:</strong> Stock Prophet is for educational and informational purposes
            only. Stock market predictions involve inherent risks and uncertainties. Past performance
            does not guarantee future results. Always consult with a qualified financial advisor before
            making investment decisions. The creators of this application are not responsible for any
            financial losses resulting from the use of this tool.
          </p>
        </div>
      </section>

      <section class="about-section contact">
        <h2>Get Started</h2>
        <p>Ready to predict stock prices? Visit the prediction page and start analyzing your favorite stocks!</p>
        <router-link to="/predict" class="btn btn-primary">
          Start Predicting →
        </router-link>
      </section>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AboutView',
};
</script>

<style scoped>
.about-view {
  min-height: calc(100vh - 100px);
  padding: 3rem 2rem;
  background: #f9f9f9;
}

.container {
  max-width: 900px;
  margin: 0 auto;
}

h1 {
  text-align: center;
  color: #333;
  margin-bottom: 3rem;
  font-size: 2.5rem;
}

.about-section {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  margin-bottom: 2rem;
}

h2 {
  color: #333;
  margin-bottom: 1rem;
  border-bottom: 2px solid #667eea;
  padding-bottom: 0.5rem;
}

p {
  color: #666;
  line-height: 1.8;
  margin-bottom: 1rem;
}

.tech-stack {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin-top: 1rem;
}

.tech-item {
  background: #f5f5f5;
  padding: 1.5rem;
  border-radius: 8px;
  border-left: 4px solid #667eea;
}

.tech-item h3 {
  color: #333;
  margin-bottom: 0.5rem;
}

.tech-item p {
  font-size: 0.9rem;
  color: #666;
  margin: 0;
}

.tech-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 1.5rem;
  margin-top: 1rem;
}

.tech-box {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 1.5rem;
  border-radius: 8px;
}

.tech-box h4 {
  margin-bottom: 1rem;
  font-size: 1.1rem;
}

.tech-box ul {
  list-style: none;
  padding: 0;
}

.tech-box li {
  padding: 0.3rem 0;
  font-size: 0.9rem;
}

.tech-box li:before {
  content: '✓ ';
  margin-right: 0.5rem;
}

.features-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1rem;
  margin-top: 1rem;
}

.feature {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.8rem;
  background: #f5f5f5;
  border-radius: 6px;
}

.feature-icon {
  color: #667eea;
  font-weight: bold;
  font-size: 1.2rem;
}

.disclaimer-box {
  background: #ffe0e0;
  border-left: 4px solid #ff6b6b;
  padding: 1.5rem;
  border-radius: 6px;
}

.disclaimer-box p {
  color: #d32f2f;
  margin: 0;
}

.contact {
  text-align: center;
}

.btn {
  display: inline-block;
  padding: 1rem 2rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 8px;
  text-decoration: none;
  font-weight: 600;
  transition: all 0.3s ease;
  margin-top: 1rem;
}

.btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

[data-theme='dark'] .about-view {
  background: #1a1a1a;
}

[data-theme='dark'] h1,
[data-theme='dark'] h2 {
  color: #ddd;
}

[data-theme='dark'] p {
  color: #aaa;
}

[data-theme='dark'] .about-section {
  background: #222;
  color: #ddd;
}

[data-theme='dark'] .tech-item {
  background: #333;
}

[data-theme='dark'] .feature {
  background: #333;
}

@media (max-width: 768px) {
  h1 {
    font-size: 1.8rem;
  }

  .about-section {
    padding: 1.5rem;
  }
}
</style>
