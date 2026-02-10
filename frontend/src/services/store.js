import { ref, computed } from 'vue';

const predictions = ref([]);
const loading = ref(false);
const error = ref(null);

export const usePredictionStore = () => {
  const addPrediction = (prediction) => {
    predictions.value.push(prediction);
  };

  const removePrediction = (symbol) => {
    predictions.value = predictions.value.filter(p => p.symbol !== symbol);
  };

  const getPrediction = (symbol) => {
    return predictions.value.find(p => p.symbol === symbol);
  };

  const clearError = () => {
    error.value = null;
  };

  return {
    predictions,
    loading,
    error,
    addPrediction,
    removePrediction,
    getPrediction,
    clearError,
  };
};
