<template>
  <div class="app">
    <Navbar />
    <main>
      <router-view />
    </main>
    <footer>
      <p>&copy; 2024 Stock Prophet. All rights reserved. | Built with Vue.js & FastAPI</p>
    </footer>
  </div>
</template>

<script>
import Navbar from './components/Navbar.vue';

export default {
  name: 'App',
  components: {
    Navbar,
  },
};
</script>

<style>
:root {
  --bg-primary: #ffffff;
  --bg-secondary: #f9f9f9;
  --text-primary: #333;
  --text-secondary: #666;
  --border-color: #ddd;
}

[data-theme='dark'] {
  --bg-primary: #1a1a1a;
  --bg-secondary: #222;
  --text-primary: #ddd;
  --text-secondary: #aaa;
  --border-color: #555;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html, body, #app {
  height: 100%;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  background: var(--bg-primary);
  color: var(--text-primary);
  transition: background-color 0.3s ease, color 0.3s ease;
}

body {
  line-height: 1.6;
}

.app {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

main {
  flex: 1;
}

footer {
  background: #f9f9f9;
  color: #666;
  text-align: center;
  padding: 2rem;
  border-top: 1px solid #ddd;
  margin-top: 4rem;
}

[data-theme='dark'] footer {
  background: #222;
  color: #aaa;
  border-top-color: #555;
}

a {
  color: #667eea;
  text-decoration: none;
}

a:hover {
  text-decoration: underline;
}

button {
  font-family: inherit;
}

input, select, textarea {
  font-family: inherit;
}

@media (max-width: 768px) {
  html {
    font-size: 14px;
  }
}
</style>
