import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

const apiTarget = process.env.VITE_API_TARGET || 'http://localhost:8000'
const base = process.env.VITE_BASE_PATH || '/'

export default defineConfig({
  plugins: [react()],
  base,
  server: {
    host: '0.0.0.0',
    port: 5173,
    watch: {
      usePolling: true,
    },
    proxy: {
      '/auth': { target: apiTarget, changeOrigin: true },
      '/employees': { target: apiTarget, changeOrigin: true },
      '/attendance': { target: apiTarget, changeOrigin: true },
      '/biometric': { target: apiTarget, changeOrigin: true },
    },
  },
})
