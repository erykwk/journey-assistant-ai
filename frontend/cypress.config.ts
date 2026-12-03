import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    // Nadpisywane zmienną CYPRESS_BASE_URL, np. dla serwera Vite (5173).
    baseUrl: 'http://localhost:3000',
    supportFile: false,
    video: false,
  },
});
