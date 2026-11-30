import { Cover, MosaicCover } from '../components/Cover'
import { IconHeart, IconMusic, IconSettings, IconShare } from '../components/Icons'
import { ImportButton } from '../components/Import'
import { btnPrimary, btnSecondary, Empty, Section } from '../components/Layout'
import { useLibrary } from '../lib/library'
import { player } from '../lib/player'
import type { Track } from '../lib/types'
import { isStandalone, ui } from '../lib/ui'

function greeting() {
  const h = new Date().getHours()
  return h < 5 ? 'Gute Nacht' : h < 11 ? 'Guten Morgen' : h < 18 ? 'Guten Tag' : 'Guten Abend'
}

function Shelf({ tracks }: { tracks: Track[] }) {
  return (
    <div className="flex gap-3 overflow-x-auto no-scrollbar px-4 snap-x">
      {tracks.map((t, i) => (
        <button key={t.id} className="w-[132px] shrink-0 text-left press snap-start" onClick={() => player.playQueue(tracks.map((x) => x.id), i)}>
          <Cover coverId={t.coverId} url={t.artworkUrl} seed={t.album + t.artist} className="w-[132px] h-[132px]" rounded="rounded-xl" />
          <div className="mt-2 text-[13px] font-medium truncate">{t.title}</div>
          <div className="text-[12px] text-mute truncate">{t.artist}</div>
        </button>
      ))}
    </div>
  )
}

export function Home() {
  const lib = useLibrary()
  const all = [...lib.tracks.values()]
  const recent = all.filter((t) => t.lastPlayedAt).sort((a, b) => b.lastPlayedAt! - a.lastPlayedAt!).slice(0, 20)
  const frequent = all.filter((t) => t.playCount > 0).sort((a, b) => b.playCount - a.playCount).slice(0, 20)
  const favs = all.filter((t) => t.favorite)
  const newest = [...all].sort((a, b) => b.addedAt - a.addedAt).slice(0, 20)

  return (
    <div className="pb-6">
      <header className="pt-safe px-4">
        <div className="flex items-center justify-between pt-5">
          <span className="font-display text-[15px] tracking-[0.5em] font-semibold pl-0.5">NOIR</span>
          <button className="p-2 -mr-2 text-mute" onClick={() => ui.go('/settings')} aria-label="Einstellungen"><IconSettings size={22} /></button>
        </div>
        <h1 className="font-display text-[32px] font-bold tracking-tight mt-4">{greeting()}</h1>
      </header>

      {!isStandalone() && (
        <button onClick={() => ui.openSheet({ type: 'install' })}
          className="mx-4 mt-4 w-[calc(100%-2rem)] flex items-center gap-3 rounded-2xl bg-gradient-to-r from-s3 to-s2 border border-white/5 p-4 text-left press">
          <IconShare className="text-accent shrink-0" />
          <span className="text-sm"><b>NOIR zum Home-Bildschirm hinzufügen</b><br /><span className="text-mute">Für Vollbild und Offline-Nutzung wie eine echte App.</span></span>
        </button>
      )}

      {lib.ready && all.length === 0 ? (
        <Empty icon={<IconMusic />} title="Deine Bibliothek ist leer"
          text="Importiere Musikdateien (MP3, M4A, WAV, FLAC) aus der Dateien-App oder Videos aus deiner Galerie (nur der Ton wird abgespielt). Alles bleibt auf diesem Gerät und läuft auch im Flugmodus.">
          <div className="flex flex-col gap-3 items-center">
            <ImportButton className={btnPrimary} label="Aus Dateien importieren" />
            <ImportButton video label="Aus Videos (Galerie)" className={btnSecondary} />
            <button className={btnSecondary} onClick={() => ui.go('/search')}>Musik suchen</button>
          </div>
        </Empty>
      ) : (
        <>
          {lib.playlists.length > 0 && (
            <div className="grid grid-cols-2 gap-2 px-4 mt-5">
              {favs.length > 0 && (
                <button onClick={() => ui.go('/favorites')} className="flex items-center gap-3 bg-s2 rounded-lg overflow-hidden press text-left">
                  <div className="w-14 h-14 bg-gradient-to-br from-accent/80 to-accent/20 grid place-items-center shrink-0"><IconHeart filled className="text-black" /></div>
                  <span className="text-[13px] font-semibold truncate pr-2">Favoriten</span>
                </button>
              )}
              {lib.playlists.slice(0, favs.length ? 5 : 6).map((p) => (
                <button key={p.id} onClick={() => ui.go(`/playlist/${p.id}`)} className="flex items-center gap-3 bg-s2 rounded-lg overflow-hidden press text-left">
                  <MosaicCover coverId={p.coverId} seed={p.id} rounded="" className="w-14 h-14 shrink-0"
                    items={p.trackIds.slice(0, 8).map((i) => lib.tracks.get(i)).filter((x) => !!x)} />
                  <span className="text-[13px] font-semibold truncate pr-2">{p.name}</span>
                </button>
              ))}
            </div>
          )}
          {recent.length > 0 && <Section title="Zuletzt gehört"><Shelf tracks={recent} /></Section>}
          {frequent.length > 2 && <Section title="Häufig gehört"><Shelf tracks={frequent} /></Section>}
          {favs.length > 0 && (
            <Section title="Favoriten" action={<button className="text-sm text-mute" onClick={() => ui.go('/favorites')}>Alle</button>}>
              <Shelf tracks={favs.sort((a, b) => (b.favoritedAt ?? 0) - (a.favoritedAt ?? 0)).slice(0, 20)} />
            </Section>
          )}
          {newest.length > 0 && <Section title="Neu hinzugefügt"><Shelf tracks={newest} /></Section>}
          {lib.playlists.length > 0 && (
            <Section title="Deine Playlists" action={<button className="text-sm text-mute" onClick={() => ui.go('/playlists')}>Alle</button>}>
              <div className="flex gap-3 overflow-x-auto no-scrollbar px-4">
                {lib.playlists.map((p) => (
                  <button key={p.id} className="w-[132px] shrink-0 text-left press" onClick={() => ui.go(`/playlist/${p.id}`)}>
                    <MosaicCover coverId={p.coverId} seed={p.id} className="w-[132px] h-[132px]" rounded="rounded-xl"
                      items={p.trackIds.slice(0, 8).map((i) => lib.tracks.get(i)).filter((x) => !!x)} />
                    <div className="mt-2 text-[13px] font-medium truncate">{p.name}</div>
                    <div className="text-[12px] text-mute">{p.trackIds.length} Songs</div>
                  </button>
                ))}
              </div>
            </Section>
          )}
        </>
      )}
    </div>
  )
}
