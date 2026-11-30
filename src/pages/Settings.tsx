import { useEffect, useState, type ReactNode } from 'react'
import { IconChevronRight } from '../components/Icons'
import { ImportButton } from '../components/Import'
import { InstallGuide } from '../components/InstallGuide'
import { PageHeader, btnSecondary } from '../components/Layout'
import { db } from '../lib/db'
import { fmtBytes } from '../lib/format'
import { deleteTracks, useLibrary } from '../lib/library'
import { player } from '../lib/player'
import { providers } from '../lib/providers'
import { updateSettings, useSettings } from '../lib/settings'
import { isIOS, isStandalone, ui } from '../lib/ui'

function Card({ title, children }: { title: string; children: ReactNode }) {
  return (
    <section className="mx-4 mt-6">
      <h2 className="text-xs uppercase tracking-[0.15em] text-mute mb-2 px-1">{title}</h2>
      <div className="bg-s1 border border-white/5 rounded-2xl p-4">{children}</div>
    </section>
  )
}

export function Settings() {
  const lib = useLibrary()
  const settings = useSettings()
  const [est, setEst] = useState<{ usage?: number; quota?: number }>({})
  const [persisted, setPersisted] = useState<boolean | null>(null)
  const [showAll, setShowAll] = useState(false)
  const [jamendo, setJamendo] = useState(settings.jamendoClientId)

  const refresh = async () => {
    try { setEst(await navigator.storage?.estimate?.() ?? {}) } catch { /* */ }
    try { setPersisted((await navigator.storage?.persisted?.()) ?? null) } catch { setPersisted(null) }
  }
  useEffect(() => { void refresh() }, [lib])

  const local = [...lib.tracks.values()].filter((t) => t.hasAudio).sort((a, b) => (b.size ?? 0) - (a.size ?? 0))
  const musicBytes = local.reduce((s, t) => s + (t.size ?? 0), 0)
  const pct = est.quota ? Math.min(100, ((est.usage ?? 0) / est.quota) * 100) : 0

  return (
    <div className="pb-10">
      <PageHeader title="Einstellungen" back />

      <Card title="Speicher">
        <div className="flex justify-between text-sm"><span>Musik auf diesem Gerät</span><span className="tabular-nums">{fmtBytes(musicBytes)} · {local.length} Songs</span></div>
        {est.quota ? (
          <>
            <div className="mt-3 h-2 rounded-full bg-white/10 overflow-hidden"><div className="h-full bg-accent" style={{ width: `${Math.max(pct, 1)}%` }} /></div>
            <div className="mt-1.5 text-xs text-mute">{fmtBytes(est.usage)} belegt von ca. {fmtBytes(est.quota)} verfügbar für NOIR (Schätzung des Browsers)</div>
          </>
        ) : <div className="mt-2 text-xs text-mute">Speicherschätzung wird von diesem Browser nicht unterstützt.</div>}
        <div className="mt-4 flex items-center justify-between gap-3">
          <div className="text-sm">
            <div>Dauerhafter Speicher</div>
            <div className="text-xs text-mute">{persisted === true ? 'Aktiv – der Browser löscht deine Musik nicht automatisch.' : persisted === false ? 'Nicht bestätigt – siehe Hinweis unten.' : 'Status unbekannt.'}</div>
          </div>
          {persisted !== true && (
            <button className="text-sm bg-s3 rounded-full px-3 py-1.5 shrink-0" onClick={async () => {
              const ok = await navigator.storage?.persist?.()
              ui.toast(ok ? 'Dauerhafter Speicher aktiviert' : 'Vom Browser (noch) nicht gewährt')
              void refresh()
            }}>Anfragen</button>
          )}
        </div>
        {isIOS() && (
          <p className="mt-3 text-xs text-mute leading-relaxed">
            iPhone: Installierte Home-Bildschirm-Apps sind von Safaris automatischer 7-Tage-Löschung ausgenommen. Bei sehr wenig freiem
            Gerätespeicher kann iOS Website-Daten trotzdem entfernen. Halte etwas Platz frei und bewahre deine Originaldateien (z. B. in iCloud Drive) auf.
          </p>
        )}
        {local.length > 0 && (
          <div className="mt-4 -mx-4 border-t border-white/5">
            <div className="px-4 pt-3 pb-1 text-xs text-mute">Größte Dateien</div>
            {(showAll ? local : local.slice(0, 5)).map((t) => (
              <div key={t.id} className="flex items-center gap-3 px-4 py-1.5 text-sm">
                <div className="flex-1 min-w-0"><div className="truncate">{t.title}</div><div className="truncate text-xs text-mute">{t.artist}</div></div>
                <span className="text-xs text-mute tabular-nums">{fmtBytes(t.size)}</span>
                <button className="text-xs text-danger" onClick={async () => {
                  if (!confirm(`„${t.title}“ löschen?`)) return
                  await deleteTracks([t.id]); player.prune(); ui.toast('Gelöscht')
                }}>Löschen</button>
              </div>
            ))}
            {local.length > 5 && <button className="px-4 py-2 text-sm text-mute" onClick={() => setShowAll(!showAll)}>{showAll ? 'Weniger' : `Alle ${local.length} anzeigen`}</button>}
          </div>
        )}
        <div className="mt-4 flex gap-2 flex-wrap">
          <ImportButton className={`${btnSecondary} text-sm py-2`} label="Aus Dateien" />
          <ImportButton video className={`${btnSecondary} text-sm py-2`} label="Aus Videos" />
          {!isIOS() && <ImportButton folder label="Ordner importieren" className={`${btnSecondary} text-sm py-2`} />}
        </div>
      </Card>

      <Card title="Klang">
        <button className="w-full flex items-center justify-between" onClick={() => ui.openSheet({ type: 'eq' })}>
          <span className="text-left"><span className="block">Equalizer, Bass & Höhen</span><span className="block text-xs text-mute">{settings.eq.enabled ? `An · ${settings.eq.preset}` : 'Aus'}</span></span>
          <IconChevronRight size={18} className="text-dim" />
        </button>
      </Card>

      <Card title="Musikquellen">
        <div className="space-y-4">
          {providers.map((p) => (
            <div key={p.id}>
              <div className="flex items-center justify-between">
                <span className="font-medium">{p.name}</span>
                <span className={`text-xs ${p.isConfigured() ? 'text-accent' : 'text-mute'}`}>{p.isConfigured() ? 'Aktiv' : 'Nicht eingerichtet'}</span>
              </div>
              <p className="text-xs text-mute mt-0.5">{p.description}</p>
              <div className="flex flex-wrap gap-1.5 mt-2">
                {([['search', 'Suche'], ['preview', 'Hörprobe'], ['fullStream', 'Voller Song'], ['download', 'Offline-Download']] as const).map(([k, l]) => (
                  <span key={k} className={`text-[10px] uppercase tracking-wider rounded px-1.5 py-0.5 border ${p.capabilities[k] ? 'border-accent/40 text-accent' : 'border-line text-dim line-through'}`}>{l}</span>
                ))}
              </div>
              {p.id === 'jamendo' && (
                <form className="flex gap-2 mt-3" onSubmit={async (e) => { e.preventDefault(); await updateSettings({ jamendoClientId: jamendo.trim() }); ui.toast('Gespeichert') }}>
                  <input value={jamendo} onChange={(e) => setJamendo(e.target.value)} placeholder="Jamendo Client-ID" aria-label="Jamendo Client-ID"
                    className="flex-1 min-w-0 bg-s3 rounded-lg px-3 py-2 text-sm outline-none placeholder:text-dim" autoCapitalize="off" autoCorrect="off" spellCheck={false} />
                  <button className="text-sm bg-s3 rounded-lg px-3">Speichern</button>
                </form>
              )}
            </div>
          ))}
          <p className="text-xs text-dim leading-relaxed">
            Spotify, Apple Music, Tidal, Deezer und YouTube erlauben keine Offline-Speicherung durch fremde Apps (DRM bzw. Nutzungsbedingungen).
            NOIR umgeht keine Kopierschutz- oder Downloadsperren.
          </p>
        </div>
      </Card>

      <Card title={isStandalone() ? 'Installation' : 'Zum Home-Bildschirm hinzufügen'}>
        <InstallGuide />
      </Card>

      <Card title="So funktioniert Offline">
        <ul className="text-sm space-y-2 text-mute leading-relaxed list-disc pl-4">
          <li><span className="text-fg">Importierte Songs</span> und Cover liegen vollständig auf deinem Gerät (IndexedDB) und laufen im Flugmodus.</li>
          <li><span className="text-fg">Playlists, Favoriten, Verlauf</span> und der letzte Wiedergabepunkt werden automatisch lokal gespeichert.</li>
          <li><span className="text-fg">Die App selbst</span> wird vom Service Worker gecacht und startet ohne Internet.</li>
          <li><span className="text-fg">Hörproben und Streams</span> aus der Suche brauchen Internet und werden nicht gespeichert.</li>
          <li><span className="text-fg">Hintergrund:</span> Auf dem iPhone läuft Musik bei gesperrtem Bildschirm in der Regel weiter, inkl. Steuerung über Sperrbildschirm, AirPods und Bluetooth. iOS garantiert das für Web-Apps aber nicht in jeder Situation (z. B. nach langer Pause oder mit aktivem Equalizer).</li>
        </ul>
      </Card>

      <Card title="Datenschutz">
        <p className="text-sm text-mute leading-relaxed">
          Kein Konto, keine Registrierung, kein Tracking. Deine Musik, Playlists und Einstellungen verlassen dieses Gerät nicht.
          Bei Online-Suchen wird nur der Suchbegriff an den jeweiligen Anbieter (Apple, ggf. Jamendo) gesendet.
          Jede Person hat ihre eigene, private Bibliothek.
        </p>
        <button className="mt-4 text-sm text-danger" onClick={async () => {
          if (!confirm('Wirklich ALLE Songs, Playlists und Einstellungen auf diesem Gerät löschen? Das kann nicht rückgängig gemacht werden.')) return
          const d = await db()
          await Promise.all((['tracks', 'audio', 'covers', 'playlists', 'kv'] as const).map((s) => d.clear(s)))
          location.hash = '/'
          location.reload()
        }}>Alle Daten auf diesem Gerät löschen</button>
      </Card>
      <p className="text-center text-xs text-dim mt-8 tracking-[0.3em]">NOIR · v{__APP_VERSION__}</p>
    </div>
  )
}
