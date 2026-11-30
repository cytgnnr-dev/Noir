import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './App'
import './index.css'
import { loadLibrary } from './lib/library'
import { player } from './lib/player'
import { loadSettings } from './lib/settings'
import { setupServiceWorker } from './lib/sw'

async function boot() {
  setupServiceWorker()
  try {
    await loadSettings()
    await loadLibrary()
    await player.restore()
  } catch (e) {
    console.error('NOIR: Start fehlgeschlagen', e)
    const root = document.getElementById('root')!
    root.innerHTML = `<div style="padding:48px 24px;font-family:-apple-system,sans-serif;color:#eee">
      <h1 style="font-size:22px">NOIR konnte nicht starten</h1>
      <p style="color:#999;font-size:14px;line-height:1.5">Der lokale Speicher ist nicht verfügbar. Im privaten Modus von Safari oder bei deaktivierten Website-Daten
      kann NOIR keine Musik speichern. Bitte öffne NOIR im normalen Modus.</p><p style="color:#666;font-size:12px">${String(e).replace(/</g, '&lt;')}</p></div>`
    return
  }
  createRoot(document.getElementById('root')!).render(
    <StrictMode>
      <App />
    </StrictMode>,
  )
}
void boot()
