import { jsonp } from './jsonp'
import type { MusicProvider, SearchResult } from './types'

interface ItunesItem {
  trackId: number
  trackName: string
  artistName: string
  collectionName?: string
  artworkUrl100?: string
  trackTimeMillis?: number
  previewUrl?: string
  trackViewUrl?: string
  releaseDate?: string
  primaryGenreName?: string
}

const country = () => {
  const l = navigator.language || 'de-DE'
  const c = l.split('-')[1]
  return (c && /^[A-Za-z]{2}$/.test(c) ? c : 'DE').toUpperCase()
}

/**
 * Apple iTunes Search API – kostenlos, ohne API-Schlüssel.
 * Liefert Metadaten, Cover und 30-Sekunden-Hörproben. KEINE vollständigen Songs, KEINE Downloads.
 */
export const itunesProvider: MusicProvider = {
  id: 'itunes',
  name: 'Apple iTunes Suche',
  description: 'Weltweiter Katalog · Cover · 30-Sekunden-Hörproben (online). Kein Download möglich.',
  capabilities: { search: true, preview: true, fullStream: false, download: false },
  isConfigured: () => true,
  async search(query, signal) {
    const url = `https://itunes.apple.com/search?term=${encodeURIComponent(query)}&media=music&entity=song&limit=40&country=${country()}`
    let data: { results: ItunesItem[] }
    try {
      const ac = new AbortController()
      const t = setTimeout(() => ac.abort(), 8000)
      signal.addEventListener('abort', () => ac.abort())
      const r = await fetch(url, { signal: ac.signal })
      clearTimeout(t)
      if (!r.ok) throw new Error(`HTTP ${r.status}`)
      data = await r.json()
    } catch (e) {
      if (signal.aborted) throw e
      data = await jsonp(url, signal) // Fallback, falls fetch/CORS scheitert (z. B. iOS)
    }
    return (data.results || []).map(
      (i): SearchResult => ({
        provider: 'itunes',
        sourceId: String(i.trackId),
        title: i.trackName,
        artist: i.artistName,
        album: i.collectionName ?? '',
        artworkUrl: i.artworkUrl100?.replace(/\/\d+x\d+bb\./, '/600x600bb.'),
        duration: (i.trackTimeMillis ?? 0) / 1000,
        year: i.releaseDate ? new Date(i.releaseDate).getFullYear() : undefined,
        genre: i.primaryGenreName,
        previewUrl: i.previewUrl,
        externalUrl: i.trackViewUrl,
      }),
    )
  },
}
