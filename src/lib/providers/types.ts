import type { TrackSource } from '../types'

/** Was ein Anbieter rechtlich/technisch erlaubt. */
export interface ProviderCapabilities {
  search: boolean
  preview: boolean // kurze Hörprobe (online)
  fullStream: boolean // vollständige Wiedergabe (online)
  download: boolean // dauerhafte Offline-Speicherung erlaubt
}

export interface SearchResult {
  provider: TrackSource
  sourceId: string
  title: string
  artist: string
  album: string
  artworkUrl?: string
  duration: number
  year?: number
  genre?: string
  previewUrl?: string
  streamUrl?: string
  downloadUrl?: string // nur gesetzt, wenn der Anbieter den Download ausdrücklich erlaubt
  externalUrl?: string
  license?: string
}

export interface MusicProvider {
  id: TrackSource
  name: string
  description: string
  capabilities: ProviderCapabilities
  isConfigured(): boolean
  search(query: string, signal: AbortSignal): Promise<SearchResult[]>
}
