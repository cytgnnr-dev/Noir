import { useRef, useSyncExternalStore } from 'react'
import { AUDIO_ACCEPT, VIDEO_ACCEPT, importFiles, type ImportProgress } from '../lib/importer'
import { addToPlaylist } from '../lib/library'
import { ui } from '../lib/ui'
import { IconImport } from './Icons'

let prog: (ImportProgress & { finished: boolean }) | null = null
const ls = new Set<() => void>()
const setProg = (p: typeof prog) => { prog = p; ls.forEach((l) => l()) }
const useProg = () => useSyncExternalStore((l) => { ls.add(l); return () => ls.delete(l) }, () => prog)

export async function runImport(files: File[], playlistId?: string) {
  if (!files.length || (prog && !prog.finished)) return
  try {
    const { progress, ids } = await importFiles(files, (p) => setProg({ ...p, finished: false }))
    if (playlistId && ids.length) await addToPlaylist(playlistId, ids)
    setProg({ ...progress, finished: true })
    if (!progress.failed.length && !progress.skipped.length) {
      setTimeout(() => prog?.finished && setProg(null), 1800)
    }
    // dauerhaften Speicher anfragen (verhindert automatisches Löschen, wo unterstützt)
    void navigator.storage?.persist?.()
  } catch (e) {
    setProg(null)
    ui.toast(`Import fehlgeschlagen: ${(e as Error).message}`)
  }
}

export function ImportButton({ playlistId, className = '', label = 'Musik importieren', folder, video }: {
  playlistId?: string; className?: string; label?: string; folder?: boolean; video?: boolean
}) {
  const ref = useRef<HTMLInputElement>(null)
  return (
    <>
      <button className={`press ${className}`} onClick={() => ref.current?.click()}>
        <IconImport size={18} />
        <span>{label}</span>
      </button>
      <input ref={ref} type="file" multiple hidden accept={folder ? undefined : video ? VIDEO_ACCEPT : AUDIO_ACCEPT} data-testid="import-input"
        {...(folder ? { webkitdirectory: '' } : {})}
        onChange={(e) => {
          const files = [...(e.target.files ?? [])]
          e.target.value = ''
          void runImport(files, playlistId)
        }} />
    </>
  )
}

export function ImportOverlay() {
  const p = useProg()
  if (!p) return null
  const pct = p.total ? Math.round((p.done / p.total) * 100) : 100
  return (
    <div className="fixed inset-x-3 z-[60] anim-rise" style={{ top: 'calc(var(--sat) + 10px)' }} role="status" data-testid="import-status">
      <div className="mx-auto max-w-xl rounded-2xl bg-s3/95 backdrop-blur-xl border border-white/5 shadow-2xl p-4">
        <div className="flex items-center justify-between text-sm">
          <span className="font-medium">{p.finished ? `Import fertig: ${p.imported} ${p.imported === 1 ? 'Song' : 'Songs'}` : `Importiere ${p.done + 1 > p.total ? p.total : p.done + 1} von ${p.total}…`}</span>
          {p.finished && <button className="text-mute text-sm" onClick={() => setProg(null)}>OK</button>}
        </div>
        {!p.finished && <div className="text-xs text-mute truncate mt-1">{p.current}</div>}
        <div className="mt-2 h-1 rounded bg-white/10 overflow-hidden"><div className="h-full bg-accent transition-all" style={{ width: `${pct}%` }} /></div>
        {p.finished && (p.skipped.length > 0 || p.failed.length > 0) && (
          <div className="mt-3 text-xs text-mute space-y-1 max-h-40 overflow-y-auto">
            {p.skipped.length > 0 && <div>{p.skipped.length} bereits vorhanden (übersprungen)</div>}
            {p.failed.map((f) => <div key={f.name} className="text-danger/90">✕ {f.name}: {f.reason}</div>)}
          </div>
        )}
      </div>
    </div>
  )
}
