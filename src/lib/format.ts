export function fmtTime(s: number) {
  if (!Number.isFinite(s) || s < 0) s = 0
  const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), sec = Math.floor(s % 60)
  return h ? `${h}:${String(m).padStart(2, '0')}:${String(sec).padStart(2, '0')}` : `${m}:${String(sec).padStart(2, '0')}`
}
export function fmtBytes(b?: number) {
  if (!b) return '0 MB'
  const u = ['B', 'KB', 'MB', 'GB', 'TB']
  let i = 0
  while (b >= 1024 && i < u.length - 1) { b /= 1024; i++ }
  return `${b.toFixed(b < 10 && i > 1 ? 1 : 0).replace('.', ',')} ${u[i]}`
}
export function fmtTotal(sec: number) {
  const m = Math.round(sec / 60)
  if (m < 60) return `${m} Min.`
  return `${Math.floor(m / 60)} Std. ${m % 60} Min.`
}
export const collator = new Intl.Collator('de', { sensitivity: 'base', numeric: true })
