import { useState } from 'react'
import { downloadTrack } from '../lib/downloads'
import { fmtBytes, fmtTime } from '../lib/format'
import { addToPlaylist, createPlaylist, deleteTracks, removeFromPlaylist, toggleFavorite, updateTrack, useLibrary } from '../lib/library'
import { player, usePlayer } from '../lib/player'
import { ui, useUi, type SheetKind } from '../lib/ui'
import { Cover, MosaicCover } from './Cover'
import { EqPanel } from './EqPanel'
import {
  IconAddSquare, IconDownload, IconExternal, IconHeart, IconLibrary, IconList, IconMusic, IconPlus, IconQueue, IconTrash, IconUp, IconX,
} from './Icons'
import { InstallGuide } from './InstallGuide'
import { Sheet, SheetButton } from './Sheet'

export function Sheets() {
  const { sheet } = useUi()
  if (!sheet) return null
  return <SheetSwitch sheet={sheet} />
}

function SheetSwitch({ sheet }: { sheet: SheetKind }) {
  const close = ui.closeSheet
  switch (sheet.type) {
    case 'track': return <TrackSheet {...sheet} />
    case 'addToPlaylist': return <AddToPlaylistSheet trackIds={sheet.trackIds} />
    case 'queue': return <QueueSheet />
    case 'eq': return <Sheet onClose={close} title="Equalizer"><EqPanel /></Sheet>
    case 'install': return <Sheet onClose={close} title="NOIR installieren"><div className="px-5 pb-4"><InstallGuide /></div></Sheet>
  }
}

const srcLabel = { local: 'Eigene Datei', itunes: 'Apple iTunes (Hörprobe)', deezer: 'Deezer (Hörprobe)', jamendo: 'Jamendo (Creative Commons)' }

function TrackSheet({ trackId, playlistId, playlistIndex }: { trackId: string; playlistId?: string; playlistIndex?: number }) {
  const lib = useLibrary()
  const t = lib.tracks.get(trackId)
  const [info, setInfo] = useState(false)
  if (!t) return null
  const close = ui.closeSheet
  const act = (fn: () => unknown, msg?: string) => () => {
    void fn()
    close()
    if (msg) ui.toast(msg)
  }
  return (
    <Sheet onClose={close}>
      <div className="flex items-center gap-3 px-5 pb-3 pt-2 border-b border-line">
        <Cover coverId={t.coverId} url={t.artworkUrl} seed={t.album + t.artist} className="w-14 h-14" />
        <div className="min-w-0">
          <div className="font-semibold truncate">{t.title}</div>
          <div className="text-sm text-mute truncate">{t.artist} · {t.album}</div>
        </div>
      </div>
      <SheetButton icon={<IconUp />} label="Als Nächstes spielen" onClick={act(() => player.playNext([t.id]), 'Wird als Nächstes gespielt')} />
      <SheetButton icon={<IconQueue />} label="Zur Warteschlange" onClick={act(() => player.addToQueue([t.id]), 'Zur Warteschlange hinzugefügt')} />
      <SheetButton icon={<IconAddSquare />} label="Zu Playlist hinzufügen" onClick={() => ui.openSheet({ type: 'addToPlaylist', trackIds: [t.id] })} />
      <SheetButton icon={<IconHeart filled={t.favorite} />} label={t.favorite ? 'Aus Favoriten entfernen' : 'Zu Favoriten'}
        onClick={act(() => toggleFavorite(t.id), t.favorite ? 'Aus Favoriten entfernt' : 'Zu Favoriten hinzugefügt')} />
      {!t.hasAudio && t.downloadUrl && (
        <SheetButton icon={<IconDownload />} label="Offline speichern" hint="Vom Anbieter freigegebener Download"
          onClick={act(() => downloadTrack(t.id).then(() => ui.toast('Offline gespeichert')).catch((e) => ui.toast(String(e.message || e))), 'Download gestartet')} />
      )}
      <SheetButton icon={<IconMusic />} label="Zum Künstler" onClick={() => ui.go(`/artist/${encodeURIComponent(t.artist)}`)} />
      <SheetButton icon={<IconLibrary />} label="Zum Album" onClick={() => ui.go(`/album/${encodeURIComponent(t.album)}/${encodeURIComponent(t.albumArtist || t.artist)}`)} />
      {t.externalUrl && (
        <SheetButton icon={<IconExternal />} label="Beim Anbieter öffnen" onClick={() => window.open(t.externalUrl, '_blank', 'noopener')} />
      )}
      {t.source === 'local' && (
        <SheetButton icon={<IconMusic />} label="Titel & Künstler ändern" onClick={() => {
          const title = prompt('Titel', t.title)
          if (title === null) return
          const artist = prompt('Künstler', t.artist)
          if (artist === null) return
          const album = prompt('Album', t.album)
          void updateTrack(t.id, { title: title.trim() || t.title, artist: artist.trim() || t.artist, album: album?.trim() || t.album })
          close()
          ui.toast('Gespeichert')
        }} />
      )}
      <SheetButton icon={<IconList />} label="Songinfo" onClick={() => setInfo(!info)} />
      {info && (
        <dl className="mx-5 mb-2 grid grid-cols-[auto_1fr] gap-x-4 gap-y-1.5 text-sm bg-s3/60 rounded-xl p-4">
          <dt className="text-mute">Quelle</dt><dd>{srcLabel[t.source]}</dd>
          <dt className="text-mute">Offline</dt><dd>{t.hasAudio ? 'Ja, lokal gespeichert' : 'Nein (nur online)'}</dd>
          {t.duration > 0 && <><dt className="text-mute">Dauer</dt><dd>{fmtTime(t.duration)}</dd></>}
          {t.size && <><dt className="text-mute">Größe</dt><dd>{fmtBytes(t.size)}</dd></>}
          {t.mime && <><dt className="text-mute">Format</dt><dd>{t.mime}</dd></>}
          {t.genre && <><dt className="text-mute">Genre</dt><dd>{t.genre}</dd></>}
          {t.year && <><dt className="text-mute">Jahr</dt><dd>{t.year}</dd></>}
          {t.fileName && <><dt className="text-mute">Datei</dt><dd className="break-all">{t.fileName}</dd></>}
          {t.license && <><dt className="text-mute">Lizenz</dt><dd className="break-all">{t.license}</dd></>}
          <dt className="text-mute">Wiedergaben</dt><dd>{t.playCount}</dd>
        </dl>
      )}
      {playlistId != null && playlistIndex != null && (
        <SheetButton icon={<IconX />} label="Aus dieser Playlist entfernen"
          onClick={act(() => removeFromPlaylist(playlistId, playlistIndex), 'Aus Playlist entfernt')} />
      )}
      <SheetButton danger icon={<IconTrash />} label={t.hasAudio ? 'Song löschen' : 'Aus Bibliothek entfernen'}
        hint={t.hasAudio ? `Gibt ${fmtBytes(t.size)} frei · entfernt ihn aus allen Playlists` : 'Entfernt ihn aus allen Playlists'}
        onClick={() => {
          if (!confirm(`„${t.title}“ wirklich löschen?`)) return
          close()
          void deleteTracks([t.id]).then(() => { player.prune(); ui.toast('Gelöscht') })
        }} />
    </Sheet>
  )
}

function AddToPlaylistSheet({ trackIds }: { trackIds: string[] }) {
  const lib = useLibrary()
  const [name, setName] = useState('')
  const add = async (id: string, pname: string) => {
    const n = await addToPlaylist(id, trackIds)
    ui.closeSheet()
    ui.toast(n ? `Zu „${pname}“ hinzugefügt` : `Bereits in „${pname}“`)
  }
  return (
    <Sheet onClose={ui.closeSheet} title="Zu Playlist hinzufügen">
      <form className="flex gap-2 px-5 pb-3" onSubmit={async (e) => {
        e.preventDefault()
        const p = await createPlaylist(name || 'Neue Playlist', trackIds)
        ui.closeSheet()
        ui.toast(`Playlist „${p.name}“ erstellt`)
      }}>
        <input value={name} onChange={(e) => setName(e.target.value)} placeholder="Neue Playlist…" aria-label="Name der neuen Playlist"
          className="flex-1 bg-s3 rounded-xl px-4 py-2.5 outline-none placeholder:text-dim" />
        <button className="press bg-fg text-black rounded-xl px-4 font-medium flex items-center gap-1"><IconPlus size={18} />Neu</button>
      </form>
      {lib.playlists.map((p) => (
        <button key={p.id} onClick={() => add(p.id, p.name)} className="w-full flex items-center gap-3 px-5 py-2 active:bg-white/5 text-left">
          <MosaicCover coverId={p.coverId} seed={p.id} items={p.trackIds.slice(0, 8).map((i) => lib.tracks.get(i)).filter((x) => !!x)} className="w-12 h-12" />
          <div className="min-w-0">
            <div className="truncate">{p.name}</div>
            <div className="text-xs text-mute">{p.trackIds.length} Songs</div>
          </div>
        </button>
      ))}
      {!lib.playlists.length && <p className="px-5 py-4 text-sm text-mute">Noch keine Playlists. Lege oben eine an.</p>}
    </Sheet>
  )
}

function QueueSheet() {
  const p = usePlayer()
  const lib = useLibrary()
  return (
    <Sheet onClose={ui.closeSheet} title="Warteschlange" tall>
      {p.queue.length === 0 && <p className="px-5 text-mute text-sm">Die Warteschlange ist leer.</p>}
      {p.queue.map((id, i) => {
        const t = lib.tracks.get(id)
        if (!t) return null
        const cur = i === p.index
        return (
          <div key={`${id}-${i}`} className={`flex items-center gap-3 px-4 py-1.5 ${i < p.index ? 'opacity-40' : ''}`}>
            <button className="flex items-center gap-3 flex-1 min-w-0 text-left" onClick={() => player.jumpTo(i)}>
              <Cover coverId={t.coverId} url={t.artworkUrl} seed={t.album + t.artist} className="w-10 h-10" />
              <div className="min-w-0">
                <div className={`truncate text-sm ${cur ? 'text-accent' : ''}`}>{t.title}</div>
                <div className="truncate text-xs text-mute">{t.artist}</div>
              </div>
            </button>
            {!cur && (
              <>
                <button aria-label="Nach oben" className="p-1.5 text-mute disabled:opacity-20" disabled={i === 0} onClick={() => player.moveInQueue(i, i - 1)}><IconUp size={18} /></button>
                <button aria-label="Nach unten" className="p-1.5 text-mute rotate-180 disabled:opacity-20" disabled={i === p.queue.length - 1} onClick={() => player.moveInQueue(i, i + 1)}><IconUp size={18} /></button>
                <button aria-label="Entfernen" className="p-1.5 text-mute" onClick={() => player.removeFromQueue(i)}><IconX size={18} /></button>
              </>
            )}
          </div>
        )
      })}
    </Sheet>
  )
}
