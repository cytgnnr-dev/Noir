import { useSyncExternalStore } from 'react'
import { downloadToLibrary } from './importer'
import { getLibrary, updateTrack } from './library'

/** Laufende Downloads: trackId -> Fortschritt 0..1 (-1 = unbekannte Größe) */
let progress: Record<string, number> = {}
const ls = new Set<() => void>()
const emit = () => ls.forEach((l) => l())

export const useDownloads = () =>
  useSyncExternalStore(
    (l) => {
      ls.add(l)
      return () => ls.delete(l)
    },
    () => progress,
  )

export async function downloadTrack(id: string) {
  const t = getLibrary().tracks.get(id)
  if (!t?.downloadUrl || t.hasAudio || id in progress) return
  progress = { ...progress, [id]: 0 }
  emit()
  try {
    const { size, mime } = await downloadToLibrary(id, t.downloadUrl, (l, total) => {
      progress = { ...progress, [id]: total ? l / total : -1 }
      emit()
    })
    await updateTrack(id, { hasAudio: true, size, mime })
  } finally {
    const { [id]: _, ...rest } = progress
    void _
    progress = rest
    emit()
  }
}
