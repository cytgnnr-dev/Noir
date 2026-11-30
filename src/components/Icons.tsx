import type { SVGProps } from 'react'

type P = SVGProps<SVGSVGElement> & { size?: number }
const I = ({ size = 24, children, ...p }: P & { children: React.ReactNode }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8}
    strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" {...p}>{children}</svg>
)
export const IconHome = (p: P) => <I {...p}><path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z" /></I>
export const IconSearch = (p: P) => <I {...p}><circle cx="11" cy="11" r="7" /><path d="m20 20-3.5-3.5" /></I>
export const IconLibrary = (p: P) => <I {...p}><path d="M4 4v16M9 4v16M14 4.5l5 15" /></I>
export const IconList = (p: P) => <I {...p}><path d="M4 6h11M4 12h11M4 18h7" /><circle cx="18" cy="17" r="2.5" /><path d="M20.5 17V7l-2 .5" /></I>
export const IconHeart = ({ filled, ...p }: P & { filled?: boolean }) => <I {...p} fill={filled ? 'currentColor' : 'none'}><path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z" /></I>
export const IconPlay = (p: P) => <I {...p} fill="currentColor" stroke="none"><path d="M7 4.8v14.4a1 1 0 0 0 1.5.86l11.7-7.2a1 1 0 0 0 0-1.72L8.5 3.94A1 1 0 0 0 7 4.8z" /></I>
export const IconPause = (p: P) => <I {...p} fill="currentColor" stroke="none"><rect x="6" y="4" width="4" height="16" rx="1.2" /><rect x="14" y="4" width="4" height="16" rx="1.2" /></I>
export const IconNext = (p: P) => <I {...p} fill="currentColor" stroke="none"><path d="M4 5.5v13a1 1 0 0 0 1.53.85L15 13.2V18a1 1 0 0 0 2 0V6a1 1 0 0 0-2 0v4.8L5.53 4.65A1 1 0 0 0 4 5.5z" /></I>
export const IconPrev = (p: P) => <I {...p} fill="currentColor" stroke="none" style={{ transform: 'scaleX(-1)' }}><path d="M4 5.5v13a1 1 0 0 0 1.53.85L15 13.2V18a1 1 0 0 0 2 0V6a1 1 0 0 0-2 0v4.8L5.53 4.65A1 1 0 0 0 4 5.5z" /></I>
export const IconShuffle = (p: P) => <I {...p}><path d="M16 3h5v5M4 20 21 3M21 16v5h-5M15 15l6 6M4 4l5 5" /></I>
export const IconRepeat = (p: P) => <I {...p}><path d="m17 2 4 4-4 4" /><path d="M3 11v-1a4 4 0 0 1 4-4h14M7 22l-4-4 4-4" /><path d="M21 13v1a4 4 0 0 1-4 4H3" /></I>
export const IconMore = (p: P) => <I {...p} fill="currentColor" stroke="none"><circle cx="5" cy="12" r="1.8" /><circle cx="12" cy="12" r="1.8" /><circle cx="19" cy="12" r="1.8" /></I>
export const IconPlus = (p: P) => <I {...p}><path d="M12 5v14M5 12h14" /></I>
export const IconChevronDown = (p: P) => <I {...p}><path d="m6 9 6 6 6-6" /></I>
export const IconChevronLeft = (p: P) => <I {...p}><path d="m15 18-6-6 6-6" /></I>
export const IconChevronRight = (p: P) => <I {...p}><path d="m9 18 6-6-6-6" /></I>
export const IconQueue = (p: P) => <I {...p}><path d="M3 6h13M3 12h13M3 18h8" /><path d="m16 15 5 3-5 3z" fill="currentColor" /></I>
export const IconSettings = (p: P) => <I {...p}><circle cx="12" cy="12" r="3" /><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z" /></I>
export const IconDownload = (p: P) => <I {...p}><path d="M12 4v11M7 10l5 5 5-5M5 20h14" /></I>
export const IconCheckCircle = (p: P) => <I {...p}><circle cx="12" cy="12" r="9" /><path d="m8 12 3 3 5-6" /></I>
export const IconTrash = (p: P) => <I {...p}><path d="M4 7h16M10 11v6M14 11v6M5 7l1 13a1 1 0 0 0 1 1h10a1 1 0 0 0 1-1l1-13M9 7V4h6v3" /></I>
export const IconEdit = (p: P) => <I {...p}><path d="M4 20h4L19 9l-4-4L4 16z" /><path d="m13.5 6.5 4 4" /></I>
export const IconUp = (p: P) => <I {...p}><path d="m6 15 6-6 6 6" /></I>
export const IconX = (p: P) => <I {...p}><path d="M6 6l12 12M18 6 6 18" /></I>
export const IconImport = (p: P) => <I {...p}><path d="M12 15V3M7 8l5-5 5 5" /><path d="M4 14v5a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-5" /></I>
export const IconShare = (p: P) => <I {...p}><path d="M12 15V3M8 7l4-4 4 4" /><path d="M6 11H5a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-8a1 1 0 0 0-1-1h-1" /></I>
export const IconSliders = (p: P) => <I {...p}><path d="M5 21v-7M5 10V3M12 21v-9M12 8V3M19 21v-5M19 12V3M2 14h6M9 8h6M16 16h6" /></I>
export const IconMusic = (p: P) => <I {...p}><path d="M9 18V5l12-2v13" /><circle cx="6" cy="18" r="3" /><circle cx="18" cy="16" r="3" /></I>
export const IconCloudOff = (p: P) => <I {...p}><path d="m2 2 20 20M17.5 19H8a5 5 0 0 1-1.3-9.8M10.5 5.2A7 7 0 0 1 19 10a4.5 4.5 0 0 1 3 7" /></I>
export const IconExternal = (p: P) => <I {...p}><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5" /></I>
export const IconClock = (p: P) => <I {...p}><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></I>
export const IconAddSquare = (p: P) => <I {...p}><rect x="3" y="3" width="18" height="18" rx="2" /><path d="M12 8v8M8 12h8" /></I>
