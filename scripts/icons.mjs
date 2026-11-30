// Erzeugt App-Icons und iOS-Startbildschirme aus SVG (node scripts/icons.mjs)
import sharp from 'sharp'
import { writeFileSync } from 'node:fs'

const mark = (s, pad = 0) => {
  // s = Kantenlänge, pad = Sicherheitsabstand (maskable)
  const c = s / 2, r = (s / 2 - pad)
  const rings = [0.82, 0.68, 0.54].map((f, i) =>
    `<circle cx="${c}" cy="${c}" r="${r * f}" fill="none" stroke="#fff" stroke-opacity="${0.07 + i * 0.03}" stroke-width="${s * 0.004}"/>`).join('')
  const w = r * 0.62, h = r * 0.70, x = c - w / 2, y = c - h / 2, t = w * 0.2
  const n = `<path d="M${x} ${y + h}V${y}h${t}l${w - 2 * t} ${h * 0.68}V${y}h${t}v${h}h-${t}l-${w - 2 * t} -${h * 0.68}V${y + h}z" fill="#fff"/>`
  return rings + n
}
const svg = (s, pad = 0, bg = true) => `<svg xmlns="http://www.w3.org/2000/svg" width="${s}" height="${s}" viewBox="0 0 ${s} ${s}">
<defs><radialGradient id="g" cx="50%" cy="35%" r="75%"><stop offset="0" stop-color="#262626"/><stop offset="1" stop-color="#000"/></radialGradient></defs>
${bg ? `<rect width="${s}" height="${s}" fill="url(#g)"/>` : ''}${mark(s, pad)}</svg>`

const png = (s, file, pad = 0) => sharp(Buffer.from(svg(s, pad))).png().toFile(file)
await png(192, 'public/icons/icon-192.png', 10)
await png(512, 'public/icons/icon-512.png', 28)
await png(512, 'public/icons/icon-maskable-512.png', 90)
await png(180, 'public/icons/apple-touch-icon.png', 10)
writeFileSync('public/favicon.svg', svg(64, 2))

// iOS Startbildschirme (CSS-Pixel-Breite, -Höhe, Pixel-Ratio)
const splash = [[430,932,3],[393,852,3],[428,926,3],[390,844,3],[414,896,3],[414,896,2],[375,812,3],[375,667,2],[440,956,3],[402,874,3]]
const links = []
for (const [w, h, d] of splash) {
  const W = w * d, H = h * d, s = Math.round(W * 0.32)
  const logo = await sharp(Buffer.from(svg(s, 0, false))).png().toBuffer()
  const word = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${Math.round(60 * d)}"><text x="50%" y="70%" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="${18 * d}" letter-spacing="${10 * d}" fill="#8a8a8a">NOIR</text></svg>`)
  const file = `splash-${W}x${H}.png`
  await sharp({ create: { width: W, height: H, channels: 4, background: '#000000' } })
    .composite([{ input: logo, top: Math.round(H / 2 - s / 2 - 30 * d), left: Math.round(W / 2 - s / 2) }, { input: word, top: Math.round(H / 2 + s / 2 - 10 * d), left: 0 }])
    .png({ compressionLevel: 9 }).toFile(`public/splash/${file}`)
  links.push(`<link rel="apple-touch-startup-image" media="(device-width: ${w}px) and (device-height: ${h}px) and (-webkit-device-pixel-ratio: ${d}) and (orientation: portrait)" href="/splash/${file}" />`)
}
writeFileSync('scripts/splash-links.html', links.join('\n'))
console.log('done')
