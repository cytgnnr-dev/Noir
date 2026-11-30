import { deezerProvider } from './deezer'
import { itunesProvider } from './itunes'
import { jamendoProvider } from './jamendo'
import type { MusicProvider } from './types'

/** Neue Anbieter hier registrieren – die UI liest alles Weitere aus dem Interface. */
export const providers: MusicProvider[] = [deezerProvider, itunesProvider, jamendoProvider]
export const activeProviders = () => providers.filter((p) => p.isConfigured())
export type { MusicProvider, SearchResult } from './types'
