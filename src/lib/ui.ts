import { useSyncExternalStore } from 'react'

export type SheetKind =
  | { type: 'track'; trackId: string; playlistId?: string; playlistIndex?: number }
  | { type: 'addToPlaylist'; trackIds: string[] }
  | { type: 'queue' }
  | { type: 'eq' }
  | { type: 'install' }

interface UiState {
  sheet: SheetKind | null
  nowPlaying: boolean
  toast: { id: number; text: string } | null
  route: string
}
let s: UiState = { sheet: null, nowPlaying: false, toast: null, route: parse() }
const ls = new Set<() => void>()
const set = (p: Partial<UiState>) => {
  s = { ...s, ...p }
  ls.forEach((l) => l())
}
function parse() {
  return location.hash.replace(/^#/, '') || '/'
}
window.addEventListener('hashchange', () => set({ route: parse(), sheet: null }))

export const useUi = () =>
  useSyncExternalStore(
    (l) => {
      ls.add(l)
      return () => ls.delete(l)
    },
    () => s,
  )
export const ui = {
  openSheet: (sheet: SheetKind) => set({ sheet }),
  closeSheet: () => set({ sheet: null }),
  setNowPlaying: (nowPlaying: boolean) => set({ nowPlaying }),
  go: (path: string) => {
    set({ nowPlaying: false, sheet: null })
    if (parse() !== path) location.hash = path
  },
  toast(text: string) {
    const id = Date.now()
    set({ toast: { id, text } })
    setTimeout(() => s.toast?.id === id && set({ toast: null }), 2600)
  },
}

export const isIOS = () =>
  /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1)
export const isStandalone = () =>
  window.matchMedia?.('(display-mode: standalone)').matches || (navigator as unknown as { standalone?: boolean }).standalone === true

const onlineLs = new Set<() => void>()
window.addEventListener('online', () => onlineLs.forEach((l) => l()))
window.addEventListener('offline', () => onlineLs.forEach((l) => l()))
export const useOnline = () =>
  useSyncExternalStore(
    (l) => {
      onlineLs.add(l)
      return () => onlineLs.delete(l)
    },
    () => navigator.onLine,
  )
