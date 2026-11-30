import { useEffect, useMemo, useRef, useState } from 'react'
import { Cover } from '../components/Cover'
import { IconAddSquare, IconClock, IconCloudOff, IconDownload, IconExternal, IconPlay, IconPlus, IconSearch, IconX } from '../components/Icons'
import { PageHeader, btnPrimary, btnSecondary } from '../components/Layout'
import { Sheet } from '../components/Sheet'
import { TrackRow } from '../components/TrackRow'
import { kvGet, kvSet } from '../lib/db'
import { downloadTrack, useDownloads } from '../lib/downloads'
import { collator, fmtTime } from '../lib/format'
import { inLibrary, upsertRemoteTrack, useLibrary } from '../lib/library'
import { player } from '../lib/player'
import { activeProviders, providers, type SearchResult } from '../lib/providers'
import { ui, useOnline } from '../lib/ui'

const norm = (s: string) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')

function kindLabel(r: SearchResult) {
  if (r.downloadUrl) return { text: 'Download erlaubt', cls: 'text-accent border-accent/40' }
  if (r.streamUrl) return { text: 'Voller Song · online', cls: 'text-fg border-white/25' }
  if (r.previewUrl) return { text: 'Hörprobe 30 s', cls: 'text-mute border-line' }
  return { text: 'Nur Info', cls: 'text-dim border-line' }
}

async function toTrack(r: SearchResult, saved = false) {
  return upsertRemoteTrack({
    title: r.title, artist: r.artist, album: r.album || 'Single', duration: r.duration, genre: r.genre, year: r.year,
    source: r.provider, sourceId: r.sourceId, hasAudio: false, artworkUrl: r.artworkUrl, previewUrl: r.previewUrl,
    streamUrl: r.streamUrl, downloadUrl: r.downloadUrl, externalUrl: r.externalUrl, license: r.license, saved,
  })
}

export function Search() {
  const lib = useLibrary()
  const online = useOnline()
  const [q, setQ] = useState('')
  const [filter, setFilter] = useState<'all' | 'library' | string>('all')
  const [results, setResults] = useState<SearchResult[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [history, setHistory] = useState<string[]>([])
  const [detail, setDetail] = useState<SearchResult | null>(null)
  const inputRef = useRef<HTMLInputElement>(null)

  useEffect(() => { void kvGet<string[]>('searchHistory', []).then(setHistory) }, [])
  const remember = (term: string) => {
    term = term.trim()
    if (term.length < 2) return
    const h = [term, ...history.filter((x) => norm(x) !== norm(term))].slice(0, 15)
    setHistory(h)
    void kvSet('searchHistory', h)
  }

  // Online-Suche (entprellt, abbrechbar)
  useEffect(() => {
    const term = q.trim()
    if (term.length < 2 || !online || filter === 'library') {
      setResults([]); setLoading(false); setError(null)
      return
    }
    const ac = new AbortController()
    setLoading(true)
    const timer = setTimeout(async () => {
      const ps = activeProviders().filter((p) => filter === 'all' || p.id === filter)
      const settled = await Promise.allSettled(ps.map((p) => p.search(term, ac.signal)))
      if (ac.signal.aborted) return
      // Zusammenführen und Dubletten (gleicher Künstler + Titel) entfernen
      const seen = new Set<string>()
      const key = (r: SearchResult) => `${norm(r.artist)}|${norm(r.title).trim()}`
      const ok = settled.flatMap((s) => (s.status === 'fulfilled' ? s.value : [])).filter((r) => {
        const k = key(r)
        if (seen.has(k)) return false
        seen.add(k)
        return true
      })
      const errs = settled.flatMap((s, i) => (s.status === 'rejected' ? [`${ps[i].name.split(' ')[0]}: ${s.reason?.message ?? 'Fehler'}`] : []))
      setResults(ok)
      setError(errs.length && !ok.length ? `Suche fehlgeschlagen (${errs.join(' · ')}). Prüfe die Internetverbindung oder Inhaltsblocker.` : null)
      setLoading(false)
    }, 350)
    return () => { clearTimeout(timer); ac.abort() }
  }, [q, online, filter])

  const local = useMemo(() => {
    const term = norm(q.trim())
    if (term.length < 1) return []
    const words = term.split(/\s+/)
    return [...lib.tracks.values()]
      .filter((t) => inLibrary(t, lib))
      .filter((t) => { const hay = norm(`${t.title} ${t.artist} ${t.album}`); return words.every((w) => hay.includes(w)) })
      .sort((a, b) => collator.compare(a.title, b.title))
      .slice(0, 30)
  }, [q, lib])

  const configured = activeProviders()
  const chips = [{ id: 'all', name: 'Alle' }, { id: 'library', name: 'Bibliothek' }, ...configured.map((p) => ({ id: p.id, name: p.name.split(' (')[0] }))]

  const playResult = async (r: SearchResult) => {
    remember(q)
    if (!r.previewUrl && !r.streamUrl) return ui.toast('Keine Hörprobe verfügbar')
    const t = await toTrack(r)
    void player.playQueue([t.id], 0, { shuffle: false })
  }

  return (
    <div className="pb-6">
      <PageHeader title="Suche" />
      <div className="sticky top-0 z-10 bg-black/85 backdrop-blur-xl px-4 pb-3 pt-1" style={{ paddingTop: 'max(4px, var(--sat))' }}>
        <form className="relative" onSubmit={(e) => { e.preventDefault(); remember(q); inputRef.current?.blur() }}>
          <IconSearch size={18} className="absolute left-3.5 top-1/2 -translate-y-1/2 text-mute" />
          <input ref={inputRef} value={q} onChange={(e) => setQ(e.target.value)} type="search" enterKeyHint="search" autoCorrect="off" autoCapitalize="off" spellCheck={false}
            placeholder="Songs, Künstler, Alben" aria-label="Suche"
            className="w-full bg-s3 rounded-xl pl-10 pr-10 py-2.5 outline-none placeholder:text-dim [&::-webkit-search-cancel-button]:hidden" />
          {q && <button type="button" className="absolute right-2 top-1/2 -translate-y-1/2 p-1.5 text-mute" onClick={() => setQ('')} aria-label="Eingabe löschen"><IconX size={16} /></button>}
        </form>
        <div className="flex gap-2 mt-3 overflow-x-auto no-scrollbar">
          {chips.map((c) => (
            <button key={c.id} onClick={() => setFilter(c.id)}
              className={`press shrink-0 rounded-full px-3.5 py-1.5 text-[13px] border ${filter === c.id ? 'bg-fg text-black border-fg' : 'border-line text-mute'}`}>{c.name}</button>
          ))}
        </div>
      </div>

      {!online && (
        <div className="mx-4 mb-3 flex items-center gap-3 rounded-xl bg-s2 p-3 text-sm text-mute">
          <IconCloudOff size={20} className="shrink-0" />Offline – Online-Suche nicht verfügbar. Deine lokale Bibliothek wird weiterhin durchsucht.
        </div>
      )}

      {!q.trim() && (
        history.length > 0 ? (
          <div className="anim-fade">
            <div className="flex justify-between items-baseline px-4 mt-2 mb-1">
              <h2 className="font-semibold">Zuletzt gesucht</h2>
              <button className="text-sm text-mute" onClick={() => { setHistory([]); void kvSet('searchHistory', []) }}>Löschen</button>
            </div>
            {history.map((h) => (
              <button key={h} onClick={() => setQ(h)} className="w-full flex items-center gap-3 px-4 py-2.5 text-left active:bg-white/5">
                <IconClock size={18} className="text-mute" /><span className="flex-1 truncate">{h}</span>
              </button>
            ))}
          </div>
        ) : (
          <div className="px-6 py-14 text-center text-mute text-sm leading-relaxed anim-fade">
            <IconSearch size={36} className="mx-auto mb-3 opacity-50" />
            Suche nach Songs und Künstlern, z. B. „PaulK Yukon“.<br />
            <span className="block text-[11px] text-dim mb-2">NOIR v{__APP_VERSION__} · Quellen: Deezer, iTunes</span>
            Online-Ergebnisse liefern Infos, Cover und – wo verfügbar – Hörproben. Vollständig offline hörbar ist eigene,
            importierte Musik sowie Titel, deren Download der Anbieter erlaubt.
          </div>
        )
      )}

      {local.length > 0 && (filter === 'all' || filter === 'library') && (
        <section className="mb-4">
          <h2 className="px-4 mt-2 mb-1 text-sm uppercase tracking-wider text-mute">In deiner Bibliothek</h2>
          {local.map((t, i) => <TrackRow key={t.id} t={t} onPlay={() => { remember(q); void player.playQueue(local.map((x) => x.id), i) }} />)}
        </section>
      )}

      {filter !== 'library' && q.trim().length >= 2 && online && (
        <section>
          {(results.length > 0 || loading) && <h2 className="px-4 mt-2 mb-1 text-sm uppercase tracking-wider text-mute">Online</h2>}
          {loading && results.length === 0 && Array.from({ length: 6 }).map((_, i) => (
            <div key={i} className="flex items-center gap-3 px-4 py-2 animate-pulse"><div className="w-12 h-12 rounded-md bg-s2" /><div className="flex-1 space-y-2"><div className="h-3 bg-s2 rounded w-2/3" /><div className="h-3 bg-s2 rounded w-1/3" /></div></div>
          ))}
          {error && <p className="px-4 py-3 text-sm text-danger">{error}</p>}
          {!loading && !error && results.length === 0 && local.length === 0 && <p className="px-4 py-6 text-sm text-mute">Keine Treffer für „{q}“.</p>}
          {results.map((r) => {
            const k = kindLabel(r)
            return (
              <div key={`${r.provider}-${r.sourceId}`} className="flex items-center gap-3 px-4 py-2 active:bg-white/5" data-testid="search-result">
                <button className="flex items-center gap-3 flex-1 min-w-0 text-left" onClick={() => { remember(q); setDetail(r) }}>
                  <Cover url={r.artworkUrl} seed={r.album + r.artist} className="w-12 h-12" />
                  <div className="min-w-0">
                    <div className="truncate text-[15px]">{r.title}</div>
                    <div className="flex items-center gap-1.5 text-[13px] text-mute min-w-0">
                      <span className={`shrink-0 text-[10px] uppercase tracking-wider border rounded px-1 py-px ${k.cls}`}>{k.text}</span>
                      <span className="truncate">{r.artist}{r.album ? ` · ${r.album}` : ''}</span>
                    </div>
                  </div>
                </button>
                {(r.previewUrl || r.streamUrl) && <button className="p-2 text-mute" aria-label="Anhören" onClick={() => playResult(r)}><IconPlay size={20} /></button>}
                <button className="p-2 -mr-2 text-mute" aria-label="Zu Playlist hinzufügen"
                  onClick={async () => { remember(q); const t = await toTrack(r); ui.openSheet({ type: 'addToPlaylist', trackIds: [t.id] }) }}>
                  <IconAddSquare size={20} />
                </button>
              </div>
            )
          })}
          {results.length > 0 && (
            <p className="px-4 pt-4 text-[11px] text-dim leading-relaxed">
              Quellen: {configured.map((p) => p.name).join(', ')}. Hörproben werden online gestreamt und nicht gespeichert.
            </p>
          )}
        </section>
      )}

      {detail && <ResultSheet r={detail} onClose={() => setDetail(null)} onPlay={() => playResult(detail)} />}
    </div>
  )
}

function ResultSheet({ r, onClose, onPlay }: { r: SearchResult; onClose: () => void; onPlay: () => void }) {
  const lib = useLibrary()
  const dl = useDownloads()
  const existing = [...lib.tracks.values()].find((t) => t.source === r.provider && t.sourceId === r.sourceId)
  const provider = providers.find((p) => p.id === r.provider)
  const k = kindLabel(r)
  const progress = existing ? dl[existing.id] : undefined
  return (
    <Sheet onClose={onClose}>
      <div className="px-5 pb-2">
        <div className="flex gap-4 items-end">
          <Cover url={r.artworkUrl} seed={r.album + r.artist} className="w-32 h-32 shadow-xl" rounded="rounded-xl" />
          <div className="min-w-0 pb-1">
            <span className={`text-[10px] uppercase tracking-wider border rounded px-1 py-px ${k.cls}`}>{k.text}</span>
            <h2 className="text-xl font-bold leading-tight mt-2">{r.title}</h2>
            <div className="text-mute">{r.artist}</div>
          </div>
        </div>
        <dl className="mt-4 grid grid-cols-[auto_1fr] gap-x-4 gap-y-1.5 text-sm">
          {r.album && <><dt className="text-mute">Album</dt><dd>{r.album}</dd></>}
          {r.year && <><dt className="text-mute">Jahr</dt><dd>{r.year}</dd></>}
          {r.genre && <><dt className="text-mute">Genre</dt><dd>{r.genre}</dd></>}
          {r.duration > 0 && <><dt className="text-mute">Länge</dt><dd>{fmtTime(r.duration)}</dd></>}
          <dt className="text-mute">Quelle</dt><dd>{provider?.name}</dd>
          {r.license && <><dt className="text-mute">Lizenz</dt><dd className="break-all"><a className="underline" href={r.license} target="_blank" rel="noreferrer">{r.license.replace(/^https?:\/\//, '')}</a></dd></>}
        </dl>
        <p className="mt-3 text-xs text-mute leading-relaxed">
          {r.downloadUrl ? 'Der Künstler erlaubt den Download unter Creative Commons. Du kannst den Song dauerhaft offline speichern.'
            : r.streamUrl ? 'Voller Song als Online-Stream. Offline-Speicherung ist für diesen Titel nicht freigegeben.'
              : 'Nur eine 30-Sekunden-Hörprobe (online). Den ganzen Song bekommst du z. B. als Kauf-Download und kannst ihn dann importieren.'}
        </p>
        <div className="grid grid-cols-2 gap-2 mt-5">
          <button className={btnPrimary} disabled={!r.previewUrl && !r.streamUrl} onClick={onPlay}>
            <IconPlay size={18} />{r.streamUrl ? 'Abspielen' : 'Hörprobe'}
          </button>
          <button className={btnSecondary} onClick={async () => { const t = await toTrack(r); ui.openSheet({ type: 'addToPlaylist', trackIds: [t.id] }) }}>
            <IconAddSquare size={18} />Playlist
          </button>
          <button className={btnSecondary} disabled={!!existing?.saved} onClick={async () => { await toTrack(r, true); ui.toast('In Bibliothek gemerkt') }}>
            <IconPlus size={18} />{existing?.saved ? 'Gemerkt' : 'Merken'}
          </button>
          {r.downloadUrl ? (
            <button className={btnSecondary} disabled={existing?.hasAudio || progress !== undefined}
              onClick={async () => {
                const t = await toTrack(r, true)
                downloadTrack(t.id).then(() => ui.toast('Offline gespeichert')).catch((e) => ui.toast(`Download fehlgeschlagen: ${e.message}`))
              }}>
              <IconDownload size={18} />
              {existing?.hasAudio ? 'Offline ✓' : progress !== undefined ? (progress < 0 ? 'Lädt…' : `${Math.round(progress * 100)} %`) : 'Download'}
            </button>
          ) : r.externalUrl ? (
            <a className={btnSecondary} href={r.externalUrl} target="_blank" rel="noreferrer"><IconExternal size={18} />Anbieter</a>
          ) : null}
        </div>
      </div>
    </Sheet>
  )
}
