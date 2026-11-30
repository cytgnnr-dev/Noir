import { useEffect } from 'react'
import { IconHeart, IconHome, IconLibrary, IconList, IconSearch } from './components/Icons'
import { ImportOverlay, runImport } from './components/Import'
import { MiniPlayer, NowPlaying } from './components/Player'
import { Sheets } from './components/Sheets'
import { usePlayer } from './lib/player'
import { ui, useOnline, useUi } from './lib/ui'
import { Home } from './pages/Home'
import { AlbumPage, ArtistPage, Library } from './pages/Library'
import { Favorites, PlaylistPage, Playlists } from './pages/Playlists'
import { Search } from './pages/Search'
import { Settings } from './pages/Settings'

const tabs = [
  { path: '/', label: 'Home', Icon: IconHome },
  { path: '/search', label: 'Suche', Icon: IconSearch },
  { path: '/library', label: 'Bibliothek', Icon: IconLibrary },
  { path: '/playlists', label: 'Playlists', Icon: IconList },
  { path: '/favorites', label: 'Favoriten', Icon: IconHeart },
]

function Route({ route }: { route: string }) {
  const [, a, b, c] = route.split('/').map((x) => { try { return decodeURIComponent(x) } catch { return x } })
  switch (a) {
    case '': case undefined: return <Home />
    case 'search': return <Search />
    case 'library': return <Library />
    case 'playlists': return <Playlists />
    case 'playlist': return <PlaylistPage id={b} />
    case 'favorites': return <Favorites />
    case 'artist': return <ArtistPage name={b} />
    case 'album': return <AlbumPage album={b} artist={c} />
    case 'settings': return <Settings />
    default: return <Home />
  }
}

function activeTab(route: string) {
  if (route.startsWith('/playlist')) return '/playlists'
  if (route.startsWith('/artist') || route.startsWith('/album')) return '/library'
  const t = tabs.find((t) => t.path !== '/' && route.startsWith(t.path))
  return t?.path ?? '/'
}

export default function App() {
  const { route, toast } = useUi()
  const p = usePlayer()
  const online = useOnline()
  const hasMini = p.index >= 0

  useEffect(() => { window.scrollTo(0, 0) }, [route])

  // Drag & Drop (Desktop)
  useEffect(() => {
    const over = (e: DragEvent) => { if (e.dataTransfer?.types.includes('Files')) e.preventDefault() }
    const drop = (e: DragEvent) => {
      if (!e.dataTransfer?.files.length) return
      e.preventDefault()
      void runImport([...e.dataTransfer.files])
    }
    window.addEventListener('dragover', over)
    window.addEventListener('drop', drop)
    return () => { window.removeEventListener('dragover', over); window.removeEventListener('drop', drop) }
  }, [])

  const current = activeTab(route)
  return (
    <div className="min-h-full">
      {!online && (
        <div className="fixed top-0 inset-x-0 z-20 pt-safe pointer-events-none">
          <div className="mx-auto w-fit mt-1 text-[11px] tracking-wide bg-s3/90 backdrop-blur rounded-full px-3 py-1 text-mute">Offline · lokale Musik verfügbar</div>
        </div>
      )}
      <main key={route} className="anim-fade mx-auto max-w-3xl" style={{ paddingBottom: `calc(var(--tabbar) + ${hasMini ? 'var(--mini) + 16px' : '12px'})` }}>
        <Route route={route} />
      </main>
      <MiniPlayer />
      <nav className="fixed bottom-0 inset-x-0 z-30 bg-black/80 backdrop-blur-2xl border-t border-white/5 pb-safe" aria-label="Hauptnavigation">
        <div className="mx-auto max-w-xl flex h-14">
          {tabs.map(({ path, label, Icon }) => {
            const on = current === path
            return (
              <button key={path} onClick={() => ui.go(path)} aria-current={on ? 'page' : undefined}
                className={`flex-1 flex flex-col items-center justify-center gap-0.5 transition-colors ${on ? 'text-fg' : 'text-dim'}`}>
                <Icon size={23} strokeWidth={on ? 2.2 : 1.7} filled={path === '/favorites' ? on : undefined} />
                <span className="text-[10px] font-medium">{label}</span>
              </button>
            )
          })}
        </div>
      </nav>
      <NowPlaying />
      <Sheets />
      <ImportOverlay />
      {toast && (
        <div key={toast.id} className="fixed inset-x-0 z-[70] flex justify-center pointer-events-none anim-rise" style={{ bottom: `calc(var(--tabbar) + ${hasMini ? '84px' : '16px'})` }} role="status">
          <div className="bg-fg text-black text-sm font-medium rounded-full px-4 py-2 shadow-xl">{toast.text}</div>
        </div>
      )}
    </div>
  )
}
