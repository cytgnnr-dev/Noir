import { db, putCover, uid } from './db'
import { addTracks, getLibrary, resizeImage } from './library'
import type { Track } from './types'

// Bewusst ohne "audio/*": iOS öffnet so direkt die Dateien-App statt der Fotomediathek.
export const AUDIO_ACCEPT =
  '.mp3,.m4a,.aac,.wav,.flac,.ogg,.oga,.opus,.aif,.aiff,.caf,audio/mpeg,audio/mp3,audio/mp4,audio/x-m4a,audio/aac,audio/wav,audio/x-wav,audio/flac,audio/x-flac,audio/aiff,audio/ogg'
// Videos (z. B. aus der Galerie): es wird nur die Tonspur abgespielt
export const VIDEO_ACCEPT = 'video/*,.mp4,.mov,.m4v'
const EXT = /\.(mp3|m4a|aac|wav|flac|ogg|oga|opus|aiff?|caf|mp4|m4v|mov)$/i

export interface ImportProgress {
  total: number
  done: number
  current: string
  imported: number
  skipped: string[] // Duplikate
  failed: { name: string; reason: string }[]
}

export function isAudioFile(f: File) {
  return f.type.startsWith('audio/') || f.type.startsWith('video/') || EXT.test(f.name)
}

/** Prüft, ob dieser Browser das Format abspielen kann. */
export function canPlay(f: File) {
  const a = document.createElement('audio')
  const ext = f.name.split('.').pop()?.toLowerCase()
  const map: Record<string, string> = {
    mp3: 'audio/mpeg', m4a: 'audio/mp4', mp4: 'audio/mp4', aac: 'audio/aac', wav: 'audio/wav',
    flac: 'audio/flac', ogg: 'audio/ogg', oga: 'audio/ogg', opus: 'audio/ogg; codecs=opus',
    aif: 'audio/aiff', aiff: 'audio/aiff', caf: 'audio/x-caf', m4v: 'video/mp4', mov: 'video/quicktime',
  }
  const types = [f.type, ext ? map[ext] : ''].filter(Boolean)
  const v = document.createElement('video')
  return types.some((t) => a.canPlayType(t) !== '' || (t.startsWith('video/') && v.canPlayType(t) !== ''))
}

function durationViaAudio(blob: Blob): Promise<number> {
  return new Promise((res) => {
    const a = document.createElement('audio')
    const u = URL.createObjectURL(blob)
    const done = (v: number) => {
      URL.revokeObjectURL(u)
      res(Number.isFinite(v) ? v : 0)
    }
    a.preload = 'metadata'
    a.onloadedmetadata = () => done(a.duration)
    a.onerror = () => done(0)
    setTimeout(() => done(0), 8000)
    a.src = u
  })
}

function guessFromName(name: string) {
  const base = name.replace(/\.[^.]+$/, '').replace(/^\d{1,3}[\s._-]+/, '').replace(/_/g, ' ')
  const m = base.split(/\s+-\s+/)
  if (m.length >= 2) return { artist: m[0].trim(), title: m.slice(1).join(' - ').trim() }
  return { artist: '', title: base.trim() }
}

export async function importFiles(
  files: File[],
  onProgress: (p: ImportProgress) => void,
): Promise<{ progress: ImportProgress; ids: string[] }> {
  const audio = files.filter(isAudioFile)
  const p: ImportProgress = { total: audio.length, done: 0, current: '', imported: 0, skipped: [], failed: [] }
  files.filter((f) => !isAudioFile(f)).forEach((f) => p.failed.push({ name: f.name, reason: 'Keine Audiodatei' }))
  onProgress({ ...p })
  const ids: string[] = []
  const known = new Set([...getLibrary().tracks.values()].map((t) => t.fingerprint).filter(Boolean))
  const { parseBlob } = await import('music-metadata')

  for (const f of audio) {
    p.current = f.name
    onProgress({ ...p })
    const fingerprint = `${f.name}|${f.size}|${f.lastModified}`
    try {
      if (known.has(fingerprint)) {
        p.skipped.push(f.name)
        continue
      }
      if (!canPlay(f)) {
        p.failed.push({ name: f.name, reason: 'Format wird von diesem Browser nicht unterstützt' })
        continue
      }
      let title = '', artist = '', album = '', albumArtist: string | undefined, genre: string | undefined
      let year: number | undefined, trackNo: number | undefined, duration = 0, coverId: string | undefined
      try {
        const meta = await parseBlob(f, { duration: false, skipPostHeaders: true })
        const c = meta.common
        title = c.title ?? ''
        artist = c.artist ?? c.getArtist?.() ?? ''
        album = c.album ?? ''
        albumArtist = c.albumArtist
        genre = c.genres?.[0]
        year = c.year
        trackNo = c.trackNumber ?? undefined
        duration = meta.format.duration ?? 0
        const pic = c.picture?.[0]
        if (pic) {
          const blob = new Blob([pic.data as BlobPart], { type: pic.format || 'image/jpeg' })
          coverId = await putCover(await resizeImage(blob, 800))
        }
      } catch (e) {
        console.warn('Metadaten nicht lesbar', f.name, e)
      }
      if (!title || !artist) {
        const g = guessFromName(f.name)
        title ||= g.title
        artist ||= g.artist || 'Unbekannter Künstler'
      }
      if (!duration) duration = await durationViaAudio(f)
      const id = uid()
      const mime = f.type || 'audio/mpeg'
      const blob = f.type ? f : new Blob([f], { type: mime })
      await (await db()).put('audio', { id, blob })
      const t: Track = {
        id, title, artist, album: album || 'Unbekanntes Album', albumArtist, genre, year, trackNo, duration,
        source: 'local', hasAudio: true, size: f.size, mime, fileName: f.name, fingerprint, coverId,
        addedAt: Date.now(), favorite: false, playCount: 0,
      }
      await addTracks([t])
      known.add(fingerprint)
      ids.push(id)
      p.imported++
    } catch (e) {
      const msg = e instanceof Error ? e.message : String(e)
      p.failed.push({
        name: f.name,
        reason: /quota/i.test(msg) ? 'Speicher voll – bitte Platz freigeben' : msg,
      })
    } finally {
      p.done++
      onProgress({ ...p })
    }
  }
  p.current = ''
  onProgress({ ...p })
  return { progress: p, ids }
}

/** Vollständige, rechtlich freigegebene Datei (z. B. Jamendo CC) herunterladen und lokal speichern. */
export async function downloadToLibrary(
  trackId: string,
  url: string,
  onProgress: (loaded: number, total: number) => void,
) {
  const r = await fetch(url, { mode: 'cors' })
  if (!r.ok || !r.body) throw new Error(`Download fehlgeschlagen (HTTP ${r.status})`)
  const total = Number(r.headers.get('content-length')) || 0
  const reader = r.body.getReader()
  const chunks: BlobPart[] = []
  let loaded = 0
  for (;;) {
    const { done, value } = await reader.read()
    if (done) break
    chunks.push(value as BlobPart)
    loaded += value.length
    onProgress(loaded, total)
  }
  const mime = r.headers.get('content-type')?.split(';')[0] || 'audio/mpeg'
  const blob = new Blob(chunks, { type: mime })
  await (await db()).put('audio', { id: trackId, blob })
  return { size: blob.size, mime }
}
