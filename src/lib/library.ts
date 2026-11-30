import { useSyncExternalStore } from 'react'
import { db, getCoverBlob, putCover, uid } from './db'
import type { Playlist, Track } from './types'

interface State {
  ready: boolean
  tracks: Map<string, Track>
  playlists: Playlist[]
}

let state: State = { ready: false, tracks: new Map(), playlists: [] }
const listeners = new Set<() => void>()
const emit = () => {
  state = { ...state }
  listeners.forEach((l) => l())
}

export function useLibrary() {
  return useSyncExternalStore(
    (l) => {
      listeners.add(l)
      return () => listeners.delete(l)
    },
    () => state,
  )
}
export const getLibrary = () => state

export async function loadLibrary() {
  const d = await db()
  const [tracks, playlists] = await Promise.all([d.getAll('tracks'), d.getAll('playlists')])
  state.tracks = new Map(tracks.map((t) => [t.id, t]))
  state.playlists = playlists.sort((a, b) => b.updatedAt - a.updatedAt)
  state.ready = true
  emit()
}

// ---------- Cover-URLs (Object-URLs werden gecacht) ----------
const coverUrls = new Map<string, string>()
const coverLoading = new Map<string, Promise<string | undefined>>()
export function coverUrlSync(id?: string) {
  return id ? coverUrls.get(id) : undefined
}
export function loadCoverUrl(id: string) {
  if (coverUrls.has(id)) return Promise.resolve(coverUrls.get(id))
  if (!coverLoading.has(id)) {
    coverLoading.set(
      id,
      getCoverBlob(id).then((b) => {
        if (!b) return undefined
        const u = URL.createObjectURL(b)
        coverUrls.set(id, u)
        return u
      }),
    )
  }
  return coverLoading.get(id)!
}

// ---------- Tracks ----------
export async function addTracks(list: Track[]) {
  const d = await db()
  const tx = d.transaction('tracks', 'readwrite')
  await Promise.all([...list.map((t) => tx.store.put(t)), tx.done])
  list.forEach((t) => state.tracks.set(t.id, t))
  emit()
}

export async function updateTrack(id: string, patch: Partial<Track>) {
  const t = state.tracks.get(id)
  if (!t) return
  const n = { ...t, ...patch }
  state.tracks.set(id, n)
  emit()
  await (await db()).put('tracks', n)
}

export async function toggleFavorite(id: string) {
  const t = state.tracks.get(id)
  if (!t) return
  await updateTrack(id, { favorite: !t.favorite, favoritedAt: !t.favorite ? Date.now() : undefined })
}

export async function recordPlay(id: string) {
  const t = state.tracks.get(id)
  if (!t) return
  await updateTrack(id, { playCount: (t.playCount || 0) + 1, lastPlayedAt: Date.now() })
}

async function coverInUse(coverId: string, exceptTrack?: string) {
  for (const t of state.tracks.values()) if (t.id !== exceptTrack && t.coverId === coverId) return true
  return state.playlists.some((p) => p.coverId === coverId)
}

export async function deleteTracks(ids: string[]) {
  const d = await db()
  for (const id of ids) {
    const t = state.tracks.get(id)
    if (!t) continue
    state.tracks.delete(id)
    await d.delete('tracks', id)
    await d.delete('audio', id)
    if (t.coverId && !(await coverInUse(t.coverId))) {
      await d.delete('covers', t.coverId)
      const u = coverUrls.get(t.coverId)
      if (u) URL.revokeObjectURL(u)
      coverUrls.delete(t.coverId)
      coverLoading.delete(t.coverId)
    }
  }
  // aus Playlists entfernen
  for (const p of state.playlists) {
    if (p.trackIds.some((x) => ids.includes(x))) {
      p.trackIds = p.trackIds.filter((x) => !ids.includes(x))
      p.updatedAt = Date.now()
      await d.put('playlists', p)
    }
  }
  state.playlists = [...state.playlists]
  emit()
}

/** Online-Ergebnis (Suche) als Bibliothekseintrag speichern bzw. vorhandenen zurückgeben. */
export async function upsertRemoteTrack(t: Omit<Track, 'id' | 'addedAt' | 'favorite' | 'playCount'>) {
  for (const x of state.tracks.values())
    if (x.source === t.source && x.sourceId && x.sourceId === t.sourceId) {
      if (t.saved && !x.saved) await updateTrack(x.id, { saved: true })
      return state.tracks.get(x.id)!
    }
  const track: Track = { ...t, id: uid(), addedAt: Date.now(), favorite: false, playCount: 0 }
  // Cover lokal sichern, damit es offline sichtbar bleibt (falls der Server CORS erlaubt)
  if (t.artworkUrl) {
    try {
      const r = await fetch(t.artworkUrl, { mode: 'cors' })
      if (r.ok) track.coverId = await putCover(await r.blob())
    } catch {
      /* Cover bleibt online-URL */
    }
  }
  await addTracks([track])
  return track
}

// ---------- Playlists ----------
async function savePlaylist(p: Playlist) {
  p.updatedAt = Date.now()
  await (await db()).put('playlists', p)
  state.playlists = [p, ...state.playlists.filter((x) => x.id !== p.id)]
  emit()
}

export async function createPlaylist(name: string, trackIds: string[] = []) {
  const p: Playlist = { id: uid(), name: name.trim() || 'Neue Playlist', trackIds, createdAt: Date.now(), updatedAt: Date.now() }
  await savePlaylist(p)
  return p
}
const findPl = (id: string) => state.playlists.find((p) => p.id === id)

export async function renamePlaylist(id: string, name: string, description?: string) {
  const p = findPl(id)
  if (p) await savePlaylist({ ...p, name: name.trim() || p.name, description })
}
export async function deletePlaylist(id: string) {
  const p = findPl(id)
  if (!p) return
  const d = await db()
  await d.delete('playlists', id)
  state.playlists = state.playlists.filter((x) => x.id !== id)
  if (p.coverId && !(await coverInUse(p.coverId))) await d.delete('covers', p.coverId)
  emit()
}
export async function addToPlaylist(id: string, trackIds: string[]) {
  const p = findPl(id)
  if (!p) return 0
  const add = trackIds.filter((t) => !p.trackIds.includes(t))
  await savePlaylist({ ...p, trackIds: [...p.trackIds, ...add] })
  return add.length
}
export async function removeFromPlaylist(id: string, index: number) {
  const p = findPl(id)
  if (!p) return
  const trackIds = [...p.trackIds]
  trackIds.splice(index, 1)
  await savePlaylist({ ...p, trackIds })
}
export async function movePlaylistTrack(id: string, from: number, to: number) {
  const p = findPl(id)
  if (!p || to < 0 || to >= p.trackIds.length) return
  const trackIds = [...p.trackIds]
  const [x] = trackIds.splice(from, 1)
  trackIds.splice(to, 0, x)
  await savePlaylist({ ...p, trackIds })
}
export async function setPlaylistCover(id: string, file: Blob | null) {
  const p = findPl(id)
  if (!p) return
  const old = p.coverId
  const coverId = file ? await putCover(await resizeImage(file, 800)) : undefined
  await savePlaylist({ ...p, coverId })
  if (old && !(await coverInUse(old))) await (await db()).delete('covers', old)
}

/** Bild verkleinern (spart Speicher) */
export async function resizeImage(file: Blob, max: number): Promise<Blob> {
  try {
    const bmp = await createImageBitmap(file)
    const s = Math.min(1, max / Math.max(bmp.width, bmp.height))
    const c = document.createElement('canvas')
    c.width = Math.round(bmp.width * s)
    c.height = Math.round(bmp.height * s)
    c.getContext('2d')!.drawImage(bmp, 0, 0, c.width, c.height)
    return await new Promise((res) => c.toBlob((b) => res(b ?? file), 'image/jpeg', 0.86))
  } catch {
    return file
  }
}

/** Sichtbar in der Bibliothek: lokale Dateien, gemerkte/favorisierte Online-Titel und Titel in Playlists */
export function inLibrary(t: Track, lib: State = state) {
  return t.hasAudio || t.saved || t.favorite || lib.playlists.some((p) => p.trackIds.includes(t.id))
}
