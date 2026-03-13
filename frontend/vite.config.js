
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 3001,
    // strictPort: true, // Bu qatorni olib tashlaymiz
    hmr: {
        clientPort: 443
    }
  }
});
