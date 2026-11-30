import { useSyncExternalStore } from 'react'
import { kvGet, kvSet } from './db'
import type { Settings } from './types'

export const EQ_FREQS = [60, 230, 910, 3600, 14000]
export const EQ_PRESETS: Record<string, number[]> = {
  Flach: [0, 0, 0, 0, 0],
  'Bass+': [6, 3, 0, 0, 0],
  Pop: [-1, 2, 4, 2, -1],
  Rock: [4, 2, -2, 2, 4],
  'Hip-Hop': [5, 3, 0, 1, 2],
  Klassik: [3, 1, -1, 1, 3],
  Vocal: [-2, 0, 3, 3, 0],
  Elektronisch: [5, 2, 0, 2, 4],
}

const defaults: Settings = {
  eq: { enabled: false, bands: [0, 0, 0, 0, 0], bass: 0, treble: 0, preset: 'Flach' },
  jamendoClientId: '',
}
let settings: Settings = defaults
const ls = new Set<() => void>()

export async function loadSettings() {
  const s = await kvGet<Partial<Settings>>('settings', {})
  settings = { ...defaults, ...s, eq: { ...defaults.eq, ...(s.eq ?? {}) } }
  ls.forEach((l) => l())
}
export const getSettings = () => settings
export async function updateSettings(patch: Partial<Settings>) {
  settings = { ...settings, ...patch }
  ls.forEach((l) => l())
  await kvSet('settings', settings)
}
export function useSettings() {
  return useSyncExternalStore(
    (l) => {
      ls.add(l)
      return () => ls.delete(l)
    },
    () => settings,
  )
}
