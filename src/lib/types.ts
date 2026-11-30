export type TrackSource = 'local' | 'itunes' | 'deezer' | 'jamendo'

/**
 * Ein Song in der Bibliothek.
 * - hasAudio=true: vollständige Audiodatei liegt lokal in IndexedDB (offline abspielbar).
 * - hasAudio=false: nur Metadaten; Wiedergabe höchstens als Online-Hörprobe/Stream (previewUrl/streamUrl).
 */
export interface Track {
  id: string
  title: string
  artist: string
  album: string
  albumArtist?: string
  duration: number // Sekunden (0 = unbekannt)
  genre?: string
  year?: number
  trackNo?: number
  source: TrackSource
  sourceId?: string
  hasAudio: boolean
  size?: number // Bytes der lokalen Audiodatei
  mime?: string
  fileName?: string
  fingerprint?: string // Name+Größe+Datum zum Erkennen von Duplikaten
  coverId?: string // lokal gespeichertes Cover (IndexedDB)
  artworkUrl?: string // Online-Cover (Fallback)
  previewUrl?: string // 30-Sekunden-Hörprobe (online)
  streamUrl?: string // vollständiger legaler Stream (online), z. B. Jamendo
  downloadUrl?: string // nur gesetzt, wenn der Anbieter Offline-Speicherung erlaubt
  externalUrl?: string // Link zum Anbieter
  license?: string
  saved?: boolean // Online-Titel ausdrücklich in der Bibliothek gemerkt
  addedAt: number
  favorite: boolean
  favoritedAt?: number
  playCount: number
  lastPlayedAt?: number
}

export interface Playlist {
  id: string
  name: string
  description?: string
  trackIds: string[]
  coverId?: string
  createdAt: number
  updatedAt: number
}

export type RepeatMode = 'off' | 'all' | 'one'

export interface EqSettings {
  enabled: boolean
  bands: number[] // dB je Band (5 Bänder)
  bass: number // dB Low-Shelf
  treble: number // dB High-Shelf
  preset: string
}

export interface Settings {
  eq: EqSettings
  jamendoClientId: string
  crossfadeHint?: boolean
}

export interface PlayerSnapshot {
  queue: string[]
  originalQueue: string[]
  index: number
  position: number
  shuffle: boolean
  repeat: RepeatMode
  volume: number
}
