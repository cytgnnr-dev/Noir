import { useMemo, useState } from 'react'
import { Cover } from '../components/Cover'
import { IconChevronRight, IconLibrary, IconPlay, IconSearch, IconShuffle } from '../components/Icons'
import { ImportButton } from '../components/Import'
import { Empty, PageHeader, btnPrimary, btnSecondary } from '../components/Layout'
import { TrackRow } from '../components/TrackRow'
import { collator, fmtBytes, fmtTotal } from '../lib/format'
import { inLibrary, useLibrary } from '../lib/library'
import { player } from '../lib/player'
import type { Track } from '../lib/types'
import { ui } from '../lib/ui'

type Tab = 'songs' | 'artists' | 'albums' | 'offline'
type Sort = 'title' | 'artist' | 'album' | 'added'
const norm = (s: string) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')

export function sortTracks(list: Track[], sort: Sort) {
  const l = [...list]
  if (sort === 'added') return l.sort((a, b) => b.addedAt - a.addedAt)
  if (sort === 'artist') return l.sort((a, b) => collator.compare(a.artist, b.artist) || collator.compare(a.album, b.album) || (a.trackNo ?? 0) - (b.trackNo ?? 0))
  if (sort === 'album') return l.sort((a, b) => collator.compare(a.album, b.album) || (a.trackNo ?? 0) - (b.trackNo ?? 0) || collator.compare(a.title, b.title))
  return l.sort((a, b) => collator.compare(a.title, b.title))
}

export function PlayButtons({ ids }: { ids: string[] }) {
  if (!ids.length) return null
  return (
    <div className="flex gap-3 px-4 py-3">
      <button className={`${btnPrimary} flex-1 press`} onClick={() => player.playQueue(ids, 0, { shuffle: false })}><IconPlay size={18} />Abspielen</button>
      <button className={`${btnSecondary} flex-1 press`} onClick={() => player.playQueue(ids, 0, { shuffle: true })}><IconShuffle size={18} />Zufall</button>
    </div>
  )
}

export function Library() {
  const lib = useLibrary()
  const [tab, setTab] = useState<Tab>(() => (sessionStorage.getItem('libTab') as Tab) || 'songs')
  const [sort, setSort] = useState<Sort>(() => (localStorage.getItem('libSort') as Sort) || 'title')
  const [filter, setFilter] = useState('')
  const all = useMemo(() => [...lib.tracks.values()].filter((t) => inLibrary(t, lib)), [lib])
  const filtered = useMemo(() => {
    const words = norm(filter.trim()).split(/\s+/).filter(Boolean)
    const base = tab === 'offline' ? all.filter((t) => t.hasAudio) : all
    return sortTracks(base.filter((t) => { const h = norm(`${t.title} ${t.artist} ${t.album}`); return words.every((w) => h.includes(w)) }), tab === 'offline' && sort === 'title' ? 'title' : sort)
  }, [all, filter, sort, tab])

  const setT = (t: Tab) => { setTab(t); try { sessionStorage.setItem('libTab', t) } catch { /* */ } }
  const setS = (s: Sort) => { setSort(s); try { localStorage.setItem('libSort', s) } catch { /* */ } }

  const artists = useMemo(() => {
    const m = new Map<string, Track[]>()
    filtered.forEach((t) => m.set(t.artist, [...(m.get(t.artist) ?? []), t]))
    return [...m.entries()].sort((a, b) => collator.compare(a[0], b[0]))
  }, [filtered])
  const albums = useMemo(() => {
    const m = new Map<string, Track[]>()
    filtered.forEach((t) => { const k = `${t.album}\u0000${t.albumArtist || t.artist}`; m.set(k, [...(m.get(k) ?? []), t]) })
    return [...m.entries()].sort((a, b) => collator.compare(a[0], b[0]))
  }, [filtered])

  const offlineBytes = all.reduce((s, t) => s + (t.hasAudio ? t.size ?? 0 : 0), 0)

  return (
    <div className="pb-6">
      <PageHeader title="Bibliothek" right={<div className="flex gap-2"><ImportButton video label="Video" className="flex items-center gap-1.5 text-sm bg-s3 rounded-full px-3 py-1.5" /><ImportButton label="Dateien" className="flex items-center gap-1.5 text-sm bg-s3 rounded-full px-3 py-1.5" /></div>} />
      {lib.ready && all.length === 0 ? (
        <Empty icon={<IconLibrary />} title="Noch keine Musik"
          text="„Aus Dateien“ öffnet die Dateien-App (z. B. Downloads oder iCloud Drive). „Aus Videos“ öffnet deine Galerie, abgespielt wird nur der Ton. Am PC kannst du auch einen ganzen Ordner wählen.">
          <div className="flex flex-col gap-3 items-center">
            <ImportButton className={btnPrimary} label="Aus Dateien importieren" />
            <ImportButton video label="Aus Videos (Galerie)" className={btnSecondary} />
            <ImportButton folder label="Ordner importieren (Desktop)" className={btnSecondary} />
          </div>
        </Empty>
      ) : (
        <>
          <div className="px-4 flex gap-1 bg-s1 mx-4 rounded-xl p-1" role="tablist">
            {([['songs', 'Songs'], ['artists', 'Künstler'], ['albums', 'Alben'], ['offline', 'Offline']] as const).map(([id, label]) => (
              <button key={id} role="tab" aria-selected={tab === id} onClick={() => setT(id)}
                className={`flex-1 rounded-lg py-1.5 text-[13px] font-medium transition-colors ${tab === id ? 'bg-s3 text-fg' : 'text-mute'}`}>{label}</button>
            ))}
          </div>
          <div className="flex gap-2 px-4 mt-3">
            <div className="relative flex-1">
              <IconSearch size={16} className="absolute left-3 top-1/2 -translate-y-1/2 text-mute" />
              <input value={filter} onChange={(e) => setFilter(e.target.value)} placeholder="Bibliothek durchsuchen" aria-label="Bibliothek durchsuchen"
                className="w-full bg-s2 rounded-lg pl-9 pr-3 py-2 text-[15px] outline-none placeholder:text-dim" />
            </div>
            <select value={sort} onChange={(e) => setS(e.target.value as Sort)} aria-label="Sortierung"
              className="bg-s2 rounded-lg px-2 text-[13px] text-mute outline-none">
              <option value="title">Titel</option><option value="artist">Künstler</option><option value="album">Album</option><option value="added">Neueste</option>
            </select>
          </div>

          {(tab === 'songs' || tab === 'offline') && (
            <>
              {tab === 'offline' && (
                <p className="px-4 pt-3 text-xs text-mute">{filtered.length} Songs · {fmtBytes(offlineBytes)} auf diesem Gerät · laufen ohne Internet</p>
              )}
              <PlayButtons ids={filtered.map((t) => t.id)} />
              {filtered.map((t, i) => <TrackRow key={t.id} t={t} onPlay={() => player.playQueue(filtered.map((x) => x.id), i)} />)}
              <p className="px-4 py-4 text-xs text-dim">{filtered.length} Songs · {fmtTotal(filtered.reduce((s, t) => s + t.duration, 0))}</p>
            </>
          )}
          {tab === 'artists' && (
            <div className="mt-2">
              {artists.map(([name, ts]) => (
                <button key={name} onClick={() => ui.go(`/artist/${encodeURIComponent(name)}`)} className="w-full flex items-center gap-3 px-4 py-2 active:bg-white/5 text-left">
                  <Cover coverId={ts.find((t) => t.coverId)?.coverId} url={ts.find((t) => t.artworkUrl)?.artworkUrl} seed={name} className="w-12 h-12" rounded="rounded-full" />
                  <div className="flex-1 min-w-0"><div className="truncate">{name}</div><div className="text-xs text-mute">{ts.length} Songs</div></div>
                  <IconChevronRight size={18} className="text-dim" />
                </button>
              ))}
            </div>
          )}
          {tab === 'albums' && (
            <div className="grid grid-cols-2 sm:grid-cols-3 gap-4 px-4 mt-4">
              {albums.map(([key, ts]) => {
                const [album, artist] = key.split('\u0000')
                return (
                  <button key={key} className="text-left press min-w-0" onClick={() => ui.go(`/album/${encodeURIComponent(album)}/${encodeURIComponent(artist)}`)}>
                    <Cover coverId={ts.find((t) => t.coverId)?.coverId} url={ts.find((t) => t.artworkUrl)?.artworkUrl} seed={album + artist} className="w-full aspect-square" rounded="rounded-xl" />
                    <div className="mt-2 text-[13px] font-medium truncate">{album}</div>
                    <div className="text-[12px] text-mute truncate">{artist}</div>
                  </button>
                )
              })}
            </div>
          )}
        </>
      )}
    </div>
  )
}

export function ArtistPage({ name }: { name: string }) {
  const lib = useLibrary()
  const tracks = sortTracks([...lib.tracks.values()].filter((t) => t.artist === name && inLibrary(t, lib)), 'album')
  const cover = tracks.find((t) => t.coverId || t.artworkUrl)
  return (
    <div className="pb-6">
      <PageHeader title="" back />
      <div className="flex flex-col items-center px-4">
        <Cover coverId={cover?.coverId} url={cover?.artworkUrl} seed={name} className="w-40 h-40 shadow-2xl" rounded="rounded-full" />
        <h1 className="font-display text-3xl font-bold mt-4 text-center">{name}</h1>
        <p className="text-sm text-mute mt-1">{tracks.length} Songs</p>
      </div>
      <PlayButtons ids={tracks.map((t) => t.id)} />
      {tracks.map((t, i) => <TrackRow key={t.id} t={t} onPlay={() => player.playQueue(tracks.map((x) => x.id), i)} />)}
      {!tracks.length && <p className="px-4 text-mute text-sm">Keine Songs dieses Künstlers in deiner Bibliothek.</p>}
    </div>
  )
}

export function AlbumPage({ album, artist }: { album: string; artist: string }) {
  const lib = useLibrary()
  const tracks = [...lib.tracks.values()]
    .filter((t) => t.album === album && (t.albumArtist || t.artist) === artist && inLibrary(t, lib))
    .sort((a, b) => (a.trackNo ?? 999) - (b.trackNo ?? 999) || collator.compare(a.title, b.title))
  const cover = tracks.find((t) => t.coverId || t.artworkUrl)
  const year = tracks.find((t) => t.year)?.year
  return (
    <div className="pb-6">
      <PageHeader title="" back />
      <div className="flex flex-col items-center px-4">
        <Cover coverId={cover?.coverId} url={cover?.artworkUrl} seed={album + artist} className="w-56 h-56 shadow-2xl shadow-black" rounded="rounded-xl" />
        <h1 className="font-display text-2xl font-bold mt-4 text-center">{album}</h1>
        <button className="text-accent mt-1" onClick={() => ui.go(`/artist/${encodeURIComponent(artist)}`)}>{artist}</button>
        <p className="text-xs text-mute mt-1">{[year, `${tracks.length} Songs`, fmtTotal(tracks.reduce((s, t) => s + t.duration, 0))].filter(Boolean).join(' · ')}</p>
      </div>
      <PlayButtons ids={tracks.map((t) => t.id)} />
      {tracks.map((t, i) => <TrackRow key={t.id} t={t} index={i + 1} showCover={false} onPlay={() => player.playQueue(tracks.map((x) => x.id), i)} />)}
    </div>
  )
}
