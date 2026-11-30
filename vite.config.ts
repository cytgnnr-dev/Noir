import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { VitePWA } from 'vite-plugin-pwa'

// BASE_PATH: '/' für Vercel/Cloudflare, '/Noir/' für GitHub Pages
const base = process.env.BASE_PATH || '/'

export default defineConfig({
  base,
  define: { __APP_VERSION__: JSON.stringify('1.2.0') },
  plugins: [
    react(),
    tailwindcss(),
    VitePWA({
      registerType: 'autoUpdate',
      injectRegister: false, // Registrierung in src/lib/sw.ts (sofortiges Update)
      includeAssets: ['favicon.svg', 'icons/*.png', 'splash/*.png'],
      manifest: {
        id: base,
        name: 'NOIR',
        short_name: 'NOIR',
        description: 'Deine private Offline-Musikbibliothek.',
        lang: 'de',
        start_url: base,
        scope: base,
        display: 'standalone',
        orientation: 'portrait',
        background_color: '#000000',
        theme_color: '#000000',
        categories: ['music', 'entertainment'],
        icons: [
          { src: 'icons/icon-192.png', sizes: '192x192', type: 'image/png' },
          { src: 'icons/icon-512.png', sizes: '512x512', type: 'image/png' },
          { src: 'icons/icon-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
      workbox: {
        globPatterns: ['**/*.{js,css,html,svg,png,webmanifest,woff2}'],
        navigateFallback: `${base}index.html`,
        maximumFileSizeToCacheInBytes: 5 * 1024 * 1024,
        cleanupOutdatedCaches: true,
        skipWaiting: true,
        clientsClaim: true,
        runtimeCaching: [
          {
            // Cover-Bilder aus der iTunes-Suche (nur <img>-Anfragen; CORS-Fetches zum lokalen Speichern gehen direkt ins Netz,
            // sonst würde eine gecachte opaque Antwort den CORS-Fetch scheitern lassen)
            urlPattern: ({ url, request }) => /^https:\/\/(is\d-ssl\.mzstatic\.com|cdn-images\.dzcdn\.net|e-cdns-images\.dzcdn\.net)\//i.test(String(url)) && request.mode === 'no-cors',
            handler: 'CacheFirst',
            options: {
              cacheName: 'artwork',
              expiration: { maxEntries: 500, maxAgeSeconds: 60 * 60 * 24 * 90 },
              cacheableResponse: { statuses: [0, 200] },
            },
          },
        ],
      },
    }),
  ],
})
