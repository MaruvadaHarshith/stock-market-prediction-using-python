const API_BASE = 'http://localhost:3001/api';

const api = {
  async get(path) {
    const res = await fetch(`${API_BASE}${path}`);
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err.error || `HTTP error ${res.status}`);
    }
    return res.json();
  },
  
  async post(path, body) {
    const res = await fetch(`${API_BASE}${path}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err.error || `HTTP error ${res.status}`);
    }
    return res.json();
  }
};

// Autocomplete Logic
function setupAutocomplete(inputId, resultsId, onSelect) {
  const input = document.getElementById(inputId);
  const resultsBox = document.getElementById(resultsId);
  let timeout = null;

  input.addEventListener('input', (e) => {
    clearTimeout(timeout);
    const query = e.target.value.trim();
    if (query.length < 2) {
      resultsBox.style.display = 'none';
      return;
    }

    timeout = setTimeout(async () => {
      try {
        const { results } = await api.get(`/stocks/search?keywords=${query}`);
        resultsBox.innerHTML = '';
        if (results.length === 0) {
          resultsBox.innerHTML = '<div class="autocomplete-item text-secondary">No results found</div>';
        } else {
          results.forEach(stock => {
            const div = document.createElement('div');
            div.className = 'autocomplete-item';
            div.innerHTML = `<strong>${stock.symbol}</strong> <small>${stock.name}</small>`;
            div.onclick = () => {
              input.value = stock.symbol;
              resultsBox.style.display = 'none';
              if (onSelect) onSelect(stock.symbol);
            };
            resultsBox.appendChild(div);
          });
        }
        resultsBox.style.display = 'block';
      } catch (err) {
        console.error('Search failed:', err);
      }
    }, 500);
  });

  document.addEventListener('click', (e) => {
    if (!input.contains(e.target) && !resultsBox.contains(e.target)) {
      resultsBox.style.display = 'none';
    }
  });
}
