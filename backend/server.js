require('dotenv').config();
const express = require('express');
const cors = require('cors');
const path = require('path');
const { connectDB } = require('./db');

const app = express();

// Connect Database
connectDB();

// Middleware
app.use(cors());
app.use(express.json());

// Routes
app.use('/api/stocks', require('./routes/stocks'));
app.use('/api/predictions', require('./routes/predictions'));

// Serve static frontend files
app.use(express.static(path.join(__dirname, '../frontend')));

// Health check endpoint
app.get('/health', (req, res) => res.json({ status: 'ok', timestamp: new Date() }));

// Catch-all route to serve frontend index.html
app.get('*', (req, res) => {
  // If it's an API route that wasn't found, return 404 JSON
  if (req.path.startsWith('/api/')) return res.status(404).json({ error: 'API route not found' });
  
  // Otherwise serve index.html for frontend routing
  res.sendFile(path.join(__dirname, '../frontend', 'index.html'));
});

// Catch unhandled rejections to prevent server crash
process.on('unhandledRejection', (err) => {
  console.log(`Error: ${err.message}`);
});

const PORT = process.env.PORT || 3001;
app.listen(PORT, () => {
  console.log(`🚀 Server running on http://localhost:${PORT}`);
  console.log(`📊 API docs: http://localhost:${PORT}/api/stocks/data/AAPL`);
});
