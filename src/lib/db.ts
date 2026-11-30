import { openDB, type DBSchema, type IDBPDatabase } from 'idb'
import type { Playlist, Track } from './types'

interface NoirDB extends DBSchema {
  tracks: { key: string; value: Track; indexes: { addedAt: number; fingerprint: string } }
  audio: { key: string; value: { id: string; blob: Blob } }
  covers: { key: string; value: { id: string; blob: Blob } }
  playlists: { key: string; value: Playlist }
  kv: { key: string; value: unknown }
}

let dbp: Promise<IDBPDatabase<NoirDB>> | null = null

export function db() {
  if (!dbp) {
    dbp = openDB<NoirDB>('noir', 1, {
      upgrade(d) {
        const t = d.createObjectStore('tracks', { keyPath: 'id' })
        t.createIndex('addedAt', 'addedAt')
        t.createIndex('fingerprint', 'fingerprint')
        d.createObjectStore('audio', { keyPath: 'id' })
        d.createObjectStore('covers', { keyPath: 'id' })
        d.createObjectStore('playlists', { keyPath: 'id' })
        d.createObjectStore('kv')
      },
      blocked() {
        console.warn('NOIR: Datenbank-Upgrade blockiert (anderer Tab offen)')
      },
    })
  }
  return dbp
}

export const uid = () =>
  (crypto.randomUUID?.() ?? `${Date.now().toString(36)}-${Math.random().toString(36).slice(2)}`)

export async function kvGet<T>(key: string, fallback: T): Promise<T> {
  const v = (await (await db()).get('kv', key)) as T | undefined
  return v === undefined ? fallback : v
}
export async function kvSet(key: string, value: unknown) {
  await (await db()).put('kv', value, key)
}

export async function getAudioBlob(id: string) {
  return (await (await db()).get('audio', id))?.blob
}
export async function getCoverBlob(id: string) {
  return (await (await db()).get('covers', id))?.blob
}
export async function putCover(blob: Blob) {
  const id = uid()
  await (await db()).put('covers', { id, blob })
  return id
}
