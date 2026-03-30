const mongoose = require('mongoose');

const WatchlistSchema = new mongoose.Schema({
  userId: { type: String, required: true, default: 'guest' },
  symbols: [{ type: String, uppercase: true, trim: true }],
  updatedAt: { type: Date, default: Date.now },
});

module.exports = mongoose.model('Watchlist', WatchlistSchema);
