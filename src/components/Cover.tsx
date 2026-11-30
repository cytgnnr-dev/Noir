import { useEffect, useState } from 'react'
import { coverUrlSync, loadCoverUrl } from '../lib/library'
import { IconMusic } from './Icons'

export function useCoverUrl(coverId?: string, fallback?: string) {
  const [url, setUrl] = useState(() => coverUrlSync(coverId))
  useEffect(() => {
    let live = true
    setUrl(coverUrlSync(coverId))
    if (coverId) void loadCoverUrl(coverId).then((u) => live && setUrl(u))
    return () => { live = false }
  }, [coverId])
  return url ?? (navigator.onLine ? fallback : undefined)
}

const hue = (s: string) => [...s].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 360, 7)

export function Cover({
  coverId, url, seed = '', className = '', rounded = 'rounded-md', alt = '',
}: { coverId?: string; url?: string; seed?: string; className?: string; rounded?: string; alt?: string }) {
  const src = useCoverUrl(coverId, url)
  const [failed, setFailed] = useState(false)
  useEffect(() => setFailed(false), [src])
  if (src && !failed)
    return (
      <img src={src} alt={alt} loading="lazy" decoding="async" draggable={false} onError={() => setFailed(true)}
        className={`object-cover bg-s2 ${rounded} ${className}`} />
    )
  const h = hue(seed || 'noir')
  return (
    <div className={`grid place-items-center ${rounded} ${className}`} aria-hidden
      style={{ background: `linear-gradient(135deg, hsl(${h} 12% 22%), hsl(${(h + 40) % 360} 10% 9%))` }}>
      <IconMusic className="w-[34%] h-[34%] text-white/35" />
    </div>
  )
}

/** Playlist-Cover: eigenes Bild oder Mosaik aus den ersten vier Songs */
export function MosaicCover({ coverId, items, seed, className = '', rounded = 'rounded-md' }: {
  coverId?: string; items: { coverId?: string; artworkUrl?: string; id: string }[]; seed: string; className?: string; rounded?: string
}) {
  if (coverId) return <Cover coverId={coverId} seed={seed} className={className} rounded={rounded} />
  const four = items.filter((t) => t.coverId || t.artworkUrl).slice(0, 4)
  if (four.length < 4)
    return <Cover coverId={four[0]?.coverId} url={four[0]?.artworkUrl} seed={seed} className={className} rounded={rounded} />
  return (
    <div className={`grid grid-cols-2 grid-rows-2 overflow-hidden ${rounded} ${className}`}>
      {four.map((t) => <Cover key={t.id} coverId={t.coverId} url={t.artworkUrl} seed={t.id} rounded="" className="w-full h-full" />)}
    </div>
  )
}
