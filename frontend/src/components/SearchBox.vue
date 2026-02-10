<template>
  <div class="search-box">
    <div class="search-container">
      <input
        v-model="searchQuery"
        @input="handleSearch"
        @keyup.enter="handleSubmit"
        type="text"
        placeholder="Enter stock symbol (e.g., AAPL, GOOGL, MSFT)"
        class="search-input"
      />
      <button @click="handleSubmit" class="search-btn" :disabled="!searchQuery.trim()">
        🔍 Predict
      </button>
    </div>

    <!-- Search Suggestions -->
    <div v-if="suggestions.length > 0" class="suggestions">
      <div
        v-for="suggestion in suggestions"
        :key="`${suggestion.symbol}-${suggestion.region}`"
        @click="selectSuggestion(suggestion)"
        class="suggestion-item"
      >
        <span class="symbol">{{ suggestion.symbol }}</span>
        <span class="name">{{ suggestion.name }}</span>
        <span class="region">{{ suggestion.region }}</span>
      </div>
    </div>

    <!-- Error Message -->
    <div v-if="error" class="error-message">
      ❌ {{ error }}
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="loading">
      <span class="spinner"></span> Searching...
    </div>
  </div>
</template>

<script>
import { ref } from 'vue';
import { stockAPI } from '../services/api';

export default {
  name: 'SearchBox',
  emits: ['search'],
  setup(props, { emit }) {
    const searchQuery = ref('');
    const suggestions = ref([]);
    const error = ref('');
    const loading = ref(false);
    let searchTimeout;

    const handleSearch = async () => {
      error.value = '';
      suggestions.value = [];

      if (!searchQuery.value.trim()) {
        return;
      }

      clearTimeout(searchTimeout);
      searchTimeout = setTimeout(async () => {
        try {
          loading.value = true;
          const results = await stockAPI.searchSymbols(searchQuery.value);
          suggestions.value = results.slice(0, 5);
        } catch (err) {
          error.value = err.message || 'Failed to search symbols';
          suggestions.value = [];
        } finally {
          loading.value = false;
        }
      }, 500);
    };

    const selectSuggestion = (suggestion) => {
      searchQuery.value = suggestion.symbol;
      suggestions.value = [];
      handleSubmit();
    };

    const handleSubmit = async () => {
      if (!searchQuery.value.trim()) {
        error.value = 'Please enter a stock symbol';
        return;
      }

      try {
        error.value = '';
        suggestions.value = [];
        emit('search', searchQuery.value.toUpperCase());
      } catch (err) {
        error.value = err.message;
      }
    };

    return {
      searchQuery,
      suggestions,
      error,
      loading,
      handleSearch,
      selectSuggestion,
      handleSubmit,
    };
  },
};
</script>

<style scoped>
.search-box {
  margin-bottom: 2rem;
}

.search-container {
  display: flex;
  gap: 1rem;
}

.search-input {
  flex: 1;
  padding: 0.9rem 1.2rem;
  font-size: 1rem;
  border: 2px solid #ddd;
  border-radius: 8px;
  transition: border-color 0.3s ease;
}

.search-input:focus {
  outline: none;
  border-color: #667eea;
}

.search-btn {
  padding: 0.9rem 2rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.search-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
}

.search-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.suggestions {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  background: white;
  border: 1px solid #ddd;
  border-top: none;
  border-radius: 0 0 8px 8px;
  max-height: 300px;
  overflow-y: auto;
  z-index: 10;
}

.suggestion-item {
  padding: 1rem 1.2rem;
  cursor: pointer;
  transition: background 0.2s ease;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
}

.suggestion-item:hover {
  background: #f5f5f5;
}

.symbol {
  font-weight: 600;
  color: #667eea;
}

.name {
  flex: 1;
  color: #666;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.region {
  color: #999;
  font-size: 0.85rem;
}

.error-message {
  color: #ff6b6b;
  margin-top: 0.5rem;
  font-weight: 500;
}

.loading {
  color: #667eea;
  margin-top: 0.5rem;
  font-weight: 500;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.spinner {
  display: inline-block;
  width: 16px;
  height: 16px;
  border: 2px solid #667eea;
  border-top: 2px solid transparent;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

[data-theme='dark'] .search-input {
  background: #333;
  color: #ddd;
  border-color: #555;
}

[data-theme='dark'] .suggestions {
  background: #222;
  border-color: #555;
}

[data-theme='dark'] .suggestion-item:hover {
  background: #333;
}

[data-theme='dark'] .name {
  color: #aaa;
}

@media (max-width: 768px) {
  .search-container {
    flex-direction: column;
  }

  .search-btn {
    width: 100%;
  }
}
</style>
