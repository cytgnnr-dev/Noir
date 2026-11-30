import { jsonp } from './jsonp'
import type { MusicProvider, SearchResult } from './types'

interface DeezerTrack {
  id: number
  title: string
  duration: number
  preview?: string
  link?: string
  artist: { name: string }
  album: { title: string; cover_xl?: string; cover_big?: string }
}
interface DeezerResp<T> {
  data?: T[]
  error?: { message?: string }
}

/**
 * Deezer API – kostenlos, ohne Schlüssel, sehr großer Katalog (>100 Mio. Titel).
 * Liefert Metadaten, Cover und 30-Sekunden-Hörproben. KEINE vollständigen Songs, KEINE Downloads.
 * Deezer erlaubt kein CORS, daher JSONP.
 */
export const deezerProvider: MusicProvider = {
  id: 'deezer',
  name: 'Deezer Suche',
  description: 'Riesiger Katalog · Cover · 30-Sekunden-Hörproben (online). Kein Download möglich.',
  capabilities: { search: true, preview: true, fullStream: false, download: false },
  isConfigured: () => true,
  async search(query, signal) {
    const d = await jsonp<DeezerResp<DeezerTrack>>(
      `https://api.deezer.com/search?q=${encodeURIComponent(query)}&limit=50&output=jsonp`,
      signal,
    )
    if (d.error) throw new Error(d.error.message || 'Deezer-Fehler')
    return (d.data ?? []).map(
      (t): SearchResult => ({
        provider: 'deezer',
        sourceId: String(t.id),
        title: t.title,
        artist: t.artist.name,
        album: t.album.title,
        artworkUrl: t.album.cover_xl || t.album.cover_big,
        duration: t.duration,
        previewUrl: t.preview || undefined,
        externalUrl: t.link,
      }),
    )
  },
}

/** Deezer-Hörproben-Links laufen nach einigen Stunden ab – vor dem Abspielen frischen Link holen. */
export async function freshDeezerPreview(id: string): Promise<string | undefined> {
  try {
    const t = await jsonp<DeezerTrack & { error?: unknown }>(`https://api.deezer.com/track/${encodeURIComponent(id)}?output=jsonp`, undefined, 5000)
    return t.preview || undefined
  } catch {
    return undefined
  }
}
