import { registerSW } from 'virtual:pwa-register'

/**
 * Service Worker registrieren. Neue Versionen werden sofort aktiviert und die Seite lädt einmal neu,
 * damit installierte Home-Bildschirm-Apps (iOS) nicht auf einer alten Version hängen bleiben.
 */
export function setupServiceWorker() {
  if (!('serviceWorker' in navigator)) return
  const update = registerSW({
    immediate: true,
    onRegisteredSW(_url, reg) {
      if (!reg) return
      const check = () => { if (navigator.onLine) void reg.update().catch(() => {}) }
      // iOS hält PWAs im Hintergrund am Leben: beim Zurückkehren und regelmäßig nach Updates schauen
      document.addEventListener('visibilitychange', () => document.visibilityState === 'visible' && check())
      setInterval(check, 30 * 60 * 1000)
    },
  })
  void update
}
