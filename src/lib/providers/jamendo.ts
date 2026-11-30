import { getSettings } from '../settings'
import type { MusicProvider, SearchResult } from './types'

interface JamendoItem {
  id: string
  name: string
  artist_name: string
  album_name: string
  image?: string
  duration: number
  audio?: string
  audiodownload?: string
  audiodownload_allowed?: boolean
  shareurl?: string
  license_ccurl?: string
  releasedate?: string
}

/**
 * Jamendo – unabhängige Musik unter Creative-Commons-Lizenzen.
 * Vollständige Songs, Download nur wenn der Künstler ihn erlaubt (audiodownload_allowed).
 * Benötigt eine kostenlose Client-ID: https://devportal.jamendo.com
 */
export const jamendoProvider: MusicProvider = {
  id: 'jamendo',
  name: 'Jamendo (Creative Commons)',
  description: 'Freie Musik unabhängiger Künstler · volle Songs · Download, wenn erlaubt. Braucht kostenlose Client-ID.',
  capabilities: { search: true, preview: true, fullStream: true, download: true },
  isConfigured: () => !!clientId(),
  async search(query, signal) {
    const id = clientId()
    if (!id) return []
    const url = `https://api.jamendo.com/v3.0/tracks/?client_id=${encodeURIComponent(id)}&format=json&limit=30&search=${encodeURIComponent(query)}&audioformat=mp32&imagesize=600&include=licenses`
    const r = await fetch(url, { signal })
    if (!r.ok) throw new Error(`Jamendo: HTTP ${r.status}`)
    const data: { headers?: { status: string; error_message?: string }; results: JamendoItem[] } = await r.json()
    if (data.headers?.status && data.headers.status !== 'success')
      throw new Error(`Jamendo: ${data.headers.error_message || data.headers.status}`)
    return data.results.map(
      (i): SearchResult => ({
        provider: 'jamendo',
        sourceId: i.id,
        title: i.name,
        artist: i.artist_name,
        album: i.album_name,
        artworkUrl: i.image || undefined,
        duration: i.duration,
        year: i.releasedate ? Number(i.releasedate.slice(0, 4)) : undefined,
        streamUrl: i.audio || undefined,
        downloadUrl: i.audiodownload_allowed && i.audiodownload ? i.audiodownload : undefined,
        externalUrl: i.shareurl,
        license: i.license_ccurl,
      }),
    )
  },
}

function clientId() {
  return getSettings().jamendoClientId?.trim() || (import.meta.env.VITE_JAMENDO_CLIENT_ID as string | undefined) || ''
}
