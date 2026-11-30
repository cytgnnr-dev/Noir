import { useMemo, useRef, useState } from 'react'
import { MosaicCover } from '../components/Cover'
import { IconChevronRight, IconEdit, IconHeart, IconImport, IconList, IconPlus, IconTrash, IconUp, IconX } from '../components/Icons'
import { runImport } from '../components/Import'
import { Empty, PageHeader, btnPrimary, btnSecondary } from '../components/Layout'
import { Sheet } from '../components/Sheet'
import { TrackRow } from '../components/TrackRow'
import { AUDIO_ACCEPT } from '../lib/importer'
import { collator, fmtTotal } from '../lib/format'
import {
  addToPlaylist, createPlaylist, deletePlaylist, inLibrary, movePlaylistTrack, removeFromPlaylist, renamePlaylist, setPlaylistCover, useLibrary,
} from '../lib/library'
import { player } from '../lib/player'
import type { Track } from '../lib/types'
import { ui } from '../lib/ui'
import { PlayButtons } from './Library'

export function Playlists() {
  const lib = useLibrary()
  const [creating, setCreating] = useState(false)
  const favCount = [...lib.tracks.values()].filter((t) => t.favorite).length
  return (
    <div className="pb-6">
      <PageHeader title="Playlists" right={
        <button className="press flex items-center gap-1.5 text-sm bg-s3 rounded-full px-3.5 py-1.5" onClick={() => setCreating(true)}><IconPlus size={16} />Neu</button>
      } />
      <button onClick={() => ui.go('/favorites')} className="w-full flex items-center gap-3 px-4 py-2 active:bg-white/5 text-left">
        <div className="w-16 h-16 rounded-md bg-gradient-to-br from-accent/80 to-accent/15 grid place-items-center"><IconHeart filled className="text-black" /></div>
        <div className="flex-1"><div className="font-medium">Favoriten</div><div className="text-xs text-mute">{favCount} Songs</div></div>
        <IconChevronRight size={18} className="text-dim" />
      </button>
      {lib.playlists.map((p) => {
        const items = p.trackIds.map((i) => lib.tracks.get(i)).filter((x): x is Track => !!x)
        return (
          <button key={p.id} onClick={() => ui.go(`/playlist/${p.id}`)} className="w-full flex items-center gap-3 px-4 py-2 active:bg-white/5 text-left" data-testid="playlist-item">
            <MosaicCover coverId={p.coverId} seed={p.id} items={items.slice(0, 8)} className="w-16 h-16" />
            <div className="flex-1 min-w-0"><div className="font-medium truncate">{p.name}</div><div className="text-xs text-mute">{p.trackIds.length} Songs · {fmtTotal(items.reduce((s, t) => s + t.duration, 0))}</div></div>
            <IconChevronRight size={18} className="text-dim" />
          </button>
        )
      })}
      {lib.ready && !lib.playlists.length && (
        <Empty icon={<IconList />} title="Noch keine Playlists" text="Erstelle deine erste Playlist und füge Songs aus deiner Bibliothek oder der Suche hinzu.">
          <button className={btnPrimary} onClick={() => setCreating(true)}><IconPlus size={18} />Playlist erstellen</button>
        </Empty>
      )}
      {creating && <NameSheet title="Neue Playlist" onClose={() => setCreating(false)} onSave={async (n) => { const p = await createPlaylist(n); setCreating(false); ui.go(`/playlist/${p.id}`) }} />}
    </div>
  )
}

function NameSheet({ title, initial = '', initialDesc = '', onSave, onClose, withDesc }: {
  title: string; initial?: string; initialDesc?: string; withDesc?: boolean; onSave: (n: string, d?: string) => void; onClose: () => void
}) {
  const [name, setName] = useState(initial)
  const [desc, setDesc] = useState(initialDesc)
  return (
    <Sheet onClose={onClose} title={title}>
      <form className="px-5 pb-3 space-y-3" onSubmit={(e) => { e.preventDefault(); if (name.trim()) onSave(name.trim(), desc.trim() || undefined) }}>
        <input autoFocus value={name} onChange={(e) => setName(e.target.value)} placeholder="Name der Playlist" aria-label="Name der Playlist" maxLength={80}
          className="w-full bg-s3 rounded-xl px-4 py-3 outline-none placeholder:text-dim" />
        {withDesc && <textarea value={desc} onChange={(e) => setDesc(e.target.value)} placeholder="Beschreibung (optional)" rows={2} maxLength={300}
          className="w-full bg-s3 rounded-xl px-4 py-3 outline-none placeholder:text-dim resize-none" />}
        <button className={`${btnPrimary} w-full`} disabled={!name.trim()}>Speichern</button>
      </form>
    </Sheet>
  )
}

export function PlaylistPage({ id }: { id: string }) {
  const lib = useLibrary()
  const p = lib.playlists.find((x) => x.id === id)
  const [edit, setEdit] = useState(false)
  const [rename, setRename] = useState(false)
  const [picker, setPicker] = useState(false)
  const coverInput = useRef<HTMLInputElement>(null)
  const importInput = useRef<HTMLInputElement>(null)
  if (!lib.ready) return null
  if (!p) return <div className="pb-6"><PageHeader title="" back /><p className="px-4 text-mute">Playlist nicht gefunden.</p></div>
  const items = p.trackIds.map((i) => lib.tracks.get(i)).filter((x): x is Track => !!x)
  const ids = items.map((t) => t.id)
  return (
    <div className="pb-6">
      <PageHeader title="" back right={
        <button className={`text-[15px] ${edit ? 'text-accent font-semibold' : 'text-mute'}`} onClick={() => setEdit(!edit)}>{edit ? 'Fertig' : 'Bearbeiten'}</button>
      } />
      <div className="flex flex-col items-center px-4">
        <button className="relative press" onClick={() => edit && coverInput.current?.click()} aria-label={edit ? 'Cover ändern' : 'Cover'}>
          <MosaicCover coverId={p.coverId} seed={p.id} items={items.slice(0, 8)} className="w-52 h-52 shadow-2xl shadow-black" rounded="rounded-xl" />
          {edit && <span className="absolute inset-0 grid place-items-center bg-black/50 rounded-xl text-sm font-medium">Cover ändern</span>}
        </button>
        <input ref={coverInput} type="file" accept="image/*" hidden onChange={async (e) => {
          const f = e.target.files?.[0]; e.target.value = ''
          if (f) { await setPlaylistCover(p.id, f); ui.toast('Cover gespeichert') }
        }} />
        <h1 className="font-display text-2xl font-bold mt-4 text-center" data-testid="playlist-title">{p.name}</h1>
        {p.description && <p className="text-sm text-mute text-center mt-1">{p.description}</p>}
        <p className="text-xs text-mute mt-1">{items.length} Songs · {fmtTotal(items.reduce((s, t) => s + t.duration, 0))}</p>
      </div>

      {edit ? (
        <div className="grid grid-cols-2 gap-2 px-4 mt-4">
          <button className={btnSecondary} onClick={() => setRename(true)}><IconEdit size={18} />Umbenennen</button>
          <button className={btnSecondary} onClick={() => setPicker(true)}><IconPlus size={18} />Songs</button>
          {p.coverId && <button className={btnSecondary} onClick={() => setPlaylistCover(p.id, null)}><IconX size={18} />Cover entf.</button>}
          <button className={`${btnSecondary} text-danger`} onClick={async () => {
            if (!confirm(`Playlist „${p.name}“ löschen? Die Songs bleiben in deiner Bibliothek.`)) return
            await deletePlaylist(p.id); ui.toast('Playlist gelöscht'); history.back()
          }}><IconTrash size={18} />Löschen</button>
        </div>
      ) : (
        <>
          <PlayButtons ids={ids} />
          <div className="flex gap-2 px-4">
            <button className="press flex-1 flex items-center justify-center gap-1.5 text-sm text-mute bg-s2 rounded-full py-2" onClick={() => setPicker(true)}><IconPlus size={16} />Songs hinzufügen</button>
            <button className="press flex-1 flex items-center justify-center gap-1.5 text-sm text-mute bg-s2 rounded-full py-2" onClick={() => importInput.current?.click()}><IconImport size={16} />Dateien importieren</button>
            <input ref={importInput} type="file" multiple accept={AUDIO_ACCEPT} hidden onChange={(e) => { const f = [...(e.target.files ?? [])]; e.target.value = ''; void runImport(f, p.id) }} />
          </div>
        </>
      )}

      <div className="mt-3">
        {items.map((t, i) => edit ? (
          <div key={`${t.id}-${i}`} className="flex items-center gap-2 px-4 py-1.5">
            <button className="p-1.5 text-danger" aria-label="Entfernen" onClick={() => removeFromPlaylist(p.id, i)}><IconX size={18} /></button>
            <div className="flex-1 min-w-0"><div className="truncate text-[15px]">{t.title}</div><div className="truncate text-xs text-mute">{t.artist}</div></div>
            <button className="p-1.5 text-mute disabled:opacity-20" aria-label="Nach oben" disabled={i === 0} onClick={() => movePlaylistTrack(p.id, i, i - 1)}><IconUp size={20} /></button>
            <button className="p-1.5 text-mute rotate-180 disabled:opacity-20" aria-label="Nach unten" disabled={i === items.length - 1} onClick={() => movePlaylistTrack(p.id, i, i + 1)}><IconUp size={20} /></button>
          </div>
        ) : (
          <TrackRow key={`${t.id}-${i}`} t={t} index={i + 1} playlistId={p.id} onPlay={() => player.playQueue(ids, i)} />
        ))}
        {!items.length && <p className="px-4 py-8 text-center text-sm text-mute">Diese Playlist ist leer.</p>}
      </div>

      {rename && <NameSheet title="Playlist bearbeiten" initial={p.name} initialDesc={p.description} withDesc onClose={() => setRename(false)}
        onSave={async (n, d) => { await renamePlaylist(p.id, n, d); setRename(false) }} />}
      {picker && <SongPicker exclude={p.trackIds} onClose={() => setPicker(false)} onAdd={async (sel) => {
        const n = await addToPlaylist(p.id, sel); setPicker(false); ui.toast(`${n} ${n === 1 ? 'Song' : 'Songs'} hinzugefügt`)
      }} />}
    </div>
  )
}

function SongPicker({ exclude, onAdd, onClose }: { exclude: string[]; onAdd: (ids: string[]) => void; onClose: () => void }) {
  const lib = useLibrary()
  const [sel, setSel] = useState<string[]>([])
  const [q, setQ] = useState('')
  const list = useMemo(() => {
    const ql = q.toLowerCase()
    return [...lib.tracks.values()].filter((t) => inLibrary(t, lib) && !exclude.includes(t.id) && `${t.title} ${t.artist} ${t.album}`.toLowerCase().includes(ql))
      .sort((a, b) => collator.compare(a.title, b.title))
  }, [lib, exclude, q])
  return (
    <Sheet onClose={onClose} title="Songs hinzufügen" tall>
      <div className="px-5 pb-2 flex gap-2 sticky top-0 bg-s2 z-10">
        <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Filtern" aria-label="Songs filtern" className="flex-1 bg-s3 rounded-xl px-4 py-2 outline-none" />
        <button className={`${btnPrimary} py-2`} disabled={!sel.length} onClick={() => onAdd(sel)}>Hinzufügen{sel.length ? ` (${sel.length})` : ''}</button>
      </div>
      {list.map((t) => {
        const on = sel.includes(t.id)
        return (
          <label key={t.id} className="flex items-center gap-3 px-5 py-2 active:bg-white/5">
            <input type="checkbox" checked={on} onChange={() => setSel(on ? sel.filter((x) => x !== t.id) : [...sel, t.id])} className="w-5 h-5 accent-[var(--color-accent)]" />
            <div className="min-w-0"><div className="truncate text-[15px]">{t.title}</div><div className="truncate text-xs text-mute">{t.artist}</div></div>
          </label>
        )
      })}
      {!list.length && <p className="px-5 py-6 text-sm text-mute">Keine weiteren Songs in der Bibliothek.</p>}
    </Sheet>
  )
}

export function Favorites() {
  const lib = useLibrary()
  const favs = [...lib.tracks.values()].filter((t) => t.favorite).sort((a, b) => (b.favoritedAt ?? 0) - (a.favoritedAt ?? 0))
  return (
    <div className="pb-6">
      <PageHeader title="Favoriten" />
      {lib.ready && !favs.length ? (
        <Empty icon={<IconHeart />} title="Noch keine Favoriten" text="Tippe beim Hören auf das Herz, um Songs hier zu sammeln." />
      ) : (
        <>
          <PlayButtons ids={favs.map((t) => t.id)} />
          {favs.map((t, i) => <TrackRow key={t.id} t={t} onPlay={() => player.playQueue(favs.map((x) => x.id), i)} />)}
        </>
      )}
    </div>
  )
}
