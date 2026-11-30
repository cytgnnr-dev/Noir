import type { Track } from '../lib/types'
import { fmtTime } from '../lib/format'
import { playability, usePlayer } from '../lib/player'
import { ui, useOnline } from '../lib/ui'
import { Cover } from './Cover'
import { IconMore } from './Icons'

export function SourceBadge({ t }: { t: Track }) {
  if (t.hasAudio) return null
  const label = t.streamUrl ? 'Stream' : t.previewUrl ? 'Hörprobe' : 'Nur Info'
  return <span className="shrink-0 text-[10px] uppercase tracking-wider border border-line text-mute rounded px-1 py-px">{label}</span>
}

export function TrackRow({ t, onPlay, index, playlistId, showCover = true, trailing }: {
  t: Track; onPlay: () => void; index?: number; playlistId?: string; showCover?: boolean; trailing?: React.ReactNode
}) {
  const p = usePlayer()
  useOnline()
  const current = p.queue[p.index] === t.id
  const unavailable = playability(t) === 'none'
  return (
    <div className={`flex items-center gap-3 px-4 py-2 active:bg-white/5 ${unavailable ? 'opacity-40' : ''}`} data-testid="track-row">
      <button className="flex items-center gap-3 flex-1 min-w-0 text-left" onClick={onPlay} aria-label={`${t.title} abspielen`}>
        {showCover ? (
          <div className="relative shrink-0">
            <Cover coverId={t.coverId} url={t.artworkUrl} seed={t.album + t.artist} className="w-12 h-12" />
            {current && (
              <div className="absolute inset-0 grid place-items-center bg-black/55 rounded-md">
                <span className={`eqbar ${p.playing ? '' : 'paused'}`}><span /><span /><span /></span>
              </div>
            )}
          </div>
        ) : (
          <span className="w-6 text-center text-sm text-mute tabular-nums shrink-0">{current ? <span className={`eqbar ${p.playing ? '' : 'paused'}`}><span /><span /></span> : (t.trackNo ?? index)}</span>
        )}
        <div className="min-w-0 flex-1">
          <div className={`truncate text-[15px] ${current ? 'text-accent' : ''}`}>{t.title}</div>
          <div className="flex items-center gap-1.5 text-[13px] text-mute min-w-0">
            <SourceBadge t={t} />
            <span className="truncate">{t.artist}</span>
          </div>
        </div>
      </button>
      {trailing ?? <span className="text-xs text-dim tabular-nums">{t.duration ? fmtTime(t.duration) : ''}</span>}
      <button className="p-2 -mr-2 text-mute" aria-label="Optionen"
        onClick={() => ui.openSheet({ type: 'track', trackId: t.id, playlistId, playlistIndex: index != null ? index - 1 : undefined })}>
        <IconMore size={20} />
      </button>
    </div>
  )
}
