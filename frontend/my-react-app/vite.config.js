import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react-swc'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/pricing': 'http://localhost:8000',
      '/admin': 'http://localhost:8000'
    }
  }
})
