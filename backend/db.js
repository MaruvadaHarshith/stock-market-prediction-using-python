const mongoose = require('mongoose');

let isConnected = false;

const connectDB = async () => {
  try {
    const conn = await mongoose.connect(process.env.MONGODB_URI);
    isConnected = true;
    console.log(`✅ MongoDB Connected: ${conn.connection.host}`);
  } catch (error) {
    console.warn(`⚠️  MongoDB unavailable (${error.message}). Running without DB — watchlist and history features disabled.`);
    // Do NOT exit — stock data & predictions still work without DB
  }
};

const isDbConnected = () => isConnected;

module.exports = { connectDB, isDbConnected };
