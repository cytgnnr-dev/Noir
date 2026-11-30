import { useEffect, useState } from 'react'
import { fmtTime } from '../lib/format'
import { toggleFavorite, useLibrary } from '../lib/library'
import { player, usePlayer } from '../lib/player'
import { useSettings } from '../lib/settings'
import { ui, useUi } from '../lib/ui'
import { Cover, useCoverUrl } from './Cover'
import {
  IconChevronDown, IconHeart, IconMore, IconNext, IconPause, IconPlay, IconPrev, IconQueue, IconRepeat, IconShuffle, IconSliders,
} from './Icons'

function useCurrent() {
  const p = usePlayer()
  const lib = useLibrary()
  return { p, t: p.queue[p.index] ? lib.tracks.get(p.queue[p.index]) : undefined }
}

export function MiniPlayer() {
  const { p, t } = useCurrent()
  if (!t) return null
  const pct = p.duration ? (p.position / p.duration) * 100 : 0
  return (
    <div className="fixed inset-x-2 z-30 anim-rise" style={{ bottom: 'calc(var(--tabbar) + 6px)' }}>
      <div className="relative mx-auto max-w-xl rounded-2xl bg-s3/90 backdrop-blur-xl border border-white/5 shadow-2xl shadow-black/60 overflow-hidden">
        <div className="flex items-center gap-3 p-2 pr-3">
          <button className="flex items-center gap-3 flex-1 min-w-0 text-left" onClick={() => ui.setNowPlaying(true)} aria-label="Player öffnen">
            <Cover coverId={t.coverId} url={t.artworkUrl} seed={t.album + t.artist} className="w-11 h-11" rounded="rounded-lg" />
            <div className="min-w-0">
              <div className="truncate text-[14px] font-medium">{t.title}</div>
              <div className="truncate text-[12px] text-mute">{p.error ?? t.artist}</div>
            </div>
          </button>
          <button className="p-2" aria-label={t.favorite ? 'Favorit entfernen' : 'Favorit'} onClick={() => toggleFavorite(t.id)}>
            <IconHeart size={22} filled={t.favorite} className={t.favorite ? 'text-accent' : 'text-mute'} />
          </button>
          <button className="p-2 press" aria-label={p.playing ? 'Pause' : 'Abspielen'} onClick={() => player.toggle()} data-testid="mini-toggle">
            {p.playing ? <IconPause size={24} /> : <IconPlay size={24} />}
          </button>
          <button className="p-2 press hidden min-[360px]:block" aria-label="Nächster Song" onClick={() => player.next()}>
            <IconNext size={20} />
          </button>
        </div>
        <div className="absolute left-3 right-3 bottom-0 h-[2px] bg-white/10 rounded">
          <div className="h-full bg-fg rounded transition-[width] duration-300" style={{ width: `${pct}%` }} />
        </div>
      </div>
    </div>
  )
}

export function NowPlaying() {
  const { nowPlaying } = useUi()
  const { p, t } = useCurrent()
  const settings = useSettings()
  const [drag, setDrag] = useState<number | null>(null)
  const bg = useCoverUrl(t?.coverId, t?.artworkUrl)
  useEffect(() => {
    if (nowPlaying && !t) ui.setNowPlaying(false)
  }, [nowPlaying, t])
  if (!nowPlaying || !t) return null
  const pos = drag ?? p.position
  const dur = p.duration || t.duration || 0
  const pct = dur ? Math.min(100, (pos / dur) * 100) : 0
  return (
    <div className="fixed inset-0 z-40 bg-black anim-up overflow-hidden" role="dialog" aria-label="Wiedergabe">
      {bg && <img src={bg} alt="" className="absolute inset-0 w-full h-full object-cover scale-125 blur-3xl opacity-45" />}
      <div className="absolute inset-0 bg-gradient-to-b from-black/30 via-black/60 to-black" />
      <div className="relative h-full flex flex-col mx-auto max-w-md px-6 pt-safe" style={{ paddingBottom: 'calc(var(--sab) + 18px)' }}>
        <div className="flex items-center justify-between py-3">
          <button className="p-2 -ml-2" onClick={() => ui.setNowPlaying(false)} aria-label="Schließen"><IconChevronDown size={28} /></button>
          <div className="text-center min-w-0">
            <div className="text-[11px] uppercase tracking-[0.2em] text-mute">
              {p.mode === 'preview' ? 'Hörprobe · 30 s' : p.mode === 'stream' ? 'Online-Stream' : 'Offline verfügbar'}
            </div>
            <div className="text-sm font-medium truncate">{t.album}</div>
          </div>
          <button className="p-2 -mr-2" onClick={() => ui.openSheet({ type: 'track', trackId: t.id })} aria-label="Optionen"><IconMore /></button>
        </div>

        <div className="flex-1 flex items-center justify-center min-h-0 py-4 overflow-hidden">
          <Cover coverId={t.coverId} url={t.artworkUrl} seed={t.album + t.artist}
            className={`w-[min(100%,max(150px,calc(100dvh-430px)))] aspect-square shadow-2xl shadow-black/80 transition-transform duration-500 ease-[var(--ease-out-soft)] ${p.playing ? 'scale-100' : 'scale-[0.88]'}`}
            rounded="rounded-2xl" />
        </div>

        <div className="flex items-center gap-3">
          <div className="min-w-0 flex-1">
            <h1 className="text-2xl font-bold tracking-tight truncate font-display" data-testid="np-title">{t.title}</h1>
            <button className="text-lg text-mute truncate max-w-full text-left" onClick={() => ui.go(`/artist/${encodeURIComponent(t.artist)}`)}>{t.artist}</button>
          </div>
          <button className="p-2 press" onClick={() => toggleFavorite(t.id)} aria-label="Favorit">
            <IconHeart size={28} filled={t.favorite} className={t.favorite ? 'text-accent' : ''} />
          </button>
        </div>
        {p.error && <p className="text-sm text-danger mt-2">{p.error}</p>}

        <div className="mt-5">
          <input type="range" className="seek" min={0} max={dur || 1} step={0.1} value={Math.min(pos, dur || 1)} aria-label="Fortschritt"
            style={{ ['--p' as string]: `${pct}%` }}
            onChange={(e) => setDrag(Number(e.target.value))}
            onPointerUp={() => { if (drag != null) player.seek(drag); setDrag(null) }}
            onKeyUp={() => { if (drag != null) player.seek(drag); setDrag(null) }}
            onTouchEnd={() => { if (drag != null) player.seek(drag); setDrag(null) }} />
          <div className="flex justify-between text-xs text-mute tabular-nums mt-0.5">
            <span>{fmtTime(pos)}</span><span>-{fmtTime(Math.max(0, dur - pos))}</span>
          </div>
        </div>

        <div className="flex items-center justify-between mt-4">
          <button className={`p-2 press ${p.shuffle ? 'text-accent' : 'text-mute'}`} onClick={() => player.toggleShuffle()} aria-label="Zufallswiedergabe" aria-pressed={p.shuffle}>
            <IconShuffle size={22} />
          </button>
          <button className="p-3 press" onClick={() => player.prev()} aria-label="Vorheriger Song"><IconPrev size={34} /></button>
          <button className="w-[74px] h-[74px] rounded-full bg-fg text-black grid place-items-center press shadow-lg" onClick={() => player.toggle()}
            aria-label={p.playing ? 'Pause' : 'Abspielen'} data-testid="np-toggle">
            {p.buffering && !p.playing ? <span className="w-7 h-7 border-[3px] border-black/20 border-t-black rounded-full animate-spin" />
              : p.playing ? <IconPause size={32} /> : <IconPlay size={32} className="ml-1" />}
          </button>
          <button className="p-3 press" onClick={() => player.next()} aria-label="Nächster Song"><IconNext size={34} /></button>
          <button className={`p-2 press relative ${p.repeat !== 'off' ? 'text-accent' : 'text-mute'}`} onClick={() => player.cycleRepeat()}
            aria-label={`Wiederholen: ${p.repeat === 'off' ? 'aus' : p.repeat === 'all' ? 'alle' : 'einen'}`}>
            <IconRepeat size={22} />
            {p.repeat === 'one' && <span className="absolute top-0.5 right-0 text-[9px] font-bold">1</span>}
          </button>
        </div>

        <div className="flex items-center justify-between mt-6 text-mute">
          <button className={`p-2 press ${settings.eq.enabled ? 'text-accent' : ''}`} onClick={() => ui.openSheet({ type: 'eq' })} aria-label="Equalizer"><IconSliders size={22} /></button>
          <span className="text-[11px] tracking-wide">{p.queue.length > 1 ? `${p.index + 1} von ${p.queue.length}` : ''}</span>
          <button className="p-2 press" onClick={() => ui.openSheet({ type: 'queue' })} aria-label="Warteschlange"><IconQueue size={22} /></button>
        </div>
      </div>
    </div>
  )
}
