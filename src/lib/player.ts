import { useSyncExternalStore } from 'react'
import { getAudioBlob, kvGet, kvSet } from './db'
import { coverUrlSync, getLibrary, loadCoverUrl, recordPlay } from './library'
import { freshDeezerPreview } from './providers/deezer'
import { EQ_FREQS, getSettings } from './settings'
import type { PlayerSnapshot, RepeatMode, Track } from './types'

export interface PlayerState {
  queue: string[]
  originalQueue: string[]
  index: number
  playing: boolean
  buffering: boolean
  position: number
  duration: number
  shuffle: boolean
  repeat: RepeatMode
  volume: number
  error: string | null
  mode: 'local' | 'preview' | 'stream' | null
}

const initial: PlayerState = {
  queue: [], originalQueue: [], index: -1, playing: false, buffering: false, position: 0, duration: 0,
  shuffle: false, repeat: 'off', volume: 1, error: null, mode: null,
}

function shuffled<T>(a: T[]) {
  const r = [...a]
  for (let i = r.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[r[i], r[j]] = [r[j], r[i]]
  }
  return r
}

/** Gibt an, ob ein Song gerade abspielbar ist (lokal immer, online nur mit Netz). */
export function playability(t: Track): 'local' | 'stream' | 'preview' | 'none' {
  if (t.hasAudio) return 'local'
  if (!navigator.onLine) return 'none'
  if (t.streamUrl) return 'stream'
  if (t.previewUrl) return 'preview'
  return 'none'
}

class Player {
  state: PlayerState = initial
  private ls = new Set<() => void>()
  private local = new Audio()
  private remote = new Audio()
  private el: HTMLAudioElement = this.local
  private objectUrl: string | null = null
  private loadToken = 0
  private counted = false
  private failStreak = 0
  private lastSave = 0
  private ctx: AudioContext | null = null
  private filters: BiquadFilterNode[] = []
  private pendingSeek: number | null = null

  constructor() {
    for (const a of [this.local, this.remote]) {
      a.preload = 'auto'
      a.setAttribute('playsinline', '')
      a.addEventListener('timeupdate', () => a === this.el && this.onTime())
      a.addEventListener('durationchange', () => a === this.el && this.set({ duration: finite(a.duration) || this.track()?.duration || 0 }))
      a.addEventListener('loadedmetadata', () => {
        if (a !== this.el) return
        if (this.pendingSeek != null) {
          try { a.currentTime = this.pendingSeek } catch { /* ignore */ }
          this.pendingSeek = null
        }
      })
      a.addEventListener('playing', () => {
        if (a !== this.el) return
        this.failStreak = 0
        this.set({ playing: true, buffering: false, error: null })
        if (!this.counted) {
          this.counted = true
          const t = this.track()
          if (t) void recordPlay(t.id)
        }
        this.updatePositionState()
      })
      a.addEventListener('pause', () => {
        if (a !== this.el) return
        this.set({ playing: false })
        void this.save()
      })
      a.addEventListener('waiting', () => a === this.el && this.set({ buffering: true }))
      a.addEventListener('canplay', () => a === this.el && this.set({ buffering: false }))
      a.addEventListener('ended', () => a === this.el && this.onEnded())
      a.addEventListener('error', () => {
        if (a !== this.el || !a.src) return
        this.set({ playing: false, buffering: false, error: 'Song konnte nicht abgespielt werden.' })
        // fehlerhaften Song überspringen, aber nicht endlos
        if (++this.failStreak < Math.min(5, this.state.queue.length)) void this.next(true)
      })
    }
    document.addEventListener('visibilitychange', () => document.visibilityState === 'hidden' && void this.save())
    window.addEventListener('pagehide', () => void this.save())
    this.setupMediaSession()
  }

  // ---------- Zustand ----------
  subscribe = (l: () => void) => {
    this.ls.add(l)
    return () => this.ls.delete(l)
  }
  private set(p: Partial<PlayerState>) {
    this.state = { ...this.state, ...p }
    this.ls.forEach((l) => l())
  }
  track(i = this.state.index): Track | undefined {
    const id = this.state.queue[i]
    return id ? getLibrary().tracks.get(id) : undefined
  }

  private onTime() {
    const position = this.el.currentTime
    if (Math.abs(position - this.state.position) >= 0.25) this.set({ position })
    if (Date.now() - this.lastSave > 5000) void this.save()
  }

  async save() {
    this.lastSave = Date.now()
    const s = this.state
    const snap: PlayerSnapshot = {
      queue: s.queue, originalQueue: s.originalQueue, index: s.index, position: this.el.currentTime || s.position,
      shuffle: s.shuffle, repeat: s.repeat, volume: s.volume,
    }
    try { await kvSet('player', snap) } catch { /* ignore */ }
  }

  /** Letzten Wiedergabepunkt nach Neustart wiederherstellen (ohne Autoplay). */
  async restore() {
    const snap = await kvGet<PlayerSnapshot | null>('player', null)
    if (!snap) return
    const lib = getLibrary().tracks
    const valid = (ids: string[]) => ids.filter((id) => lib.has(id))
    const queue = valid(snap.queue)
    if (!queue.length) return
    const currentId = snap.queue[snap.index]
    const index = Math.max(0, queue.indexOf(currentId))
    this.set({
      queue, originalQueue: valid(snap.originalQueue ?? snap.queue), index, shuffle: snap.shuffle,
      repeat: snap.repeat, volume: snap.volume ?? 1, position: queue[index] === currentId ? snap.position : 0,
    })
    await this.load(index, false, queue[index] === currentId ? snap.position : 0)
  }

  // ---------- Laden ----------
  private async load(index: number, autoplay: boolean, startAt = 0) {
    const token = ++this.loadToken
    const t = this.track(index)
    this.set({ index, position: startAt, duration: t?.duration ?? 0, error: null, buffering: autoplay })
    this.counted = false
    if (!t) return
    this.local.pause()
    this.remote.pause()
    const how = playability(t)
    if (how === 'none') {
      this.set({
        playing: false, buffering: false, mode: null,
        error: t.hasAudio ? 'Datei fehlt.' : 'Offline nicht verfügbar – nur lokal gespeicherte Songs laufen ohne Internet.',
      })
      if (autoplay && ++this.failStreak < Math.min(5, this.state.queue.length)) return this.next(true)
      return
    }
    if (how === 'local') {
      const blob = await getAudioBlob(t.id)
      if (token !== this.loadToken) return
      if (!blob) {
        this.set({ error: 'Audiodatei nicht gefunden.', playing: false, buffering: false })
        return
      }
      if (this.objectUrl) URL.revokeObjectURL(this.objectUrl)
      this.objectUrl = URL.createObjectURL(blob)
      this.el = this.local
      this.remote.removeAttribute('src')
      this.remote.load()
      this.local.src = this.objectUrl
    } else {
      let url = (how === 'stream' ? t.streamUrl : t.previewUrl)!
      const exp = Number(/exp=(\d+)/.exec(url)?.[1] ?? 0) * 1000
      if (how === 'preview' && t.source === 'deezer' && t.sourceId && exp < Date.now() + 60_000) {
        url = (await freshDeezerPreview(t.sourceId)) ?? url
        if (token !== this.loadToken) return
      }
      this.el = this.remote
      this.local.removeAttribute('src')
      this.remote.src = url
    }
    this.set({ mode: how })
    this.el.volume = this.state.volume
    this.pendingSeek = startAt > 0 ? startAt : null
    this.el.load()
    this.updateMediaSession(t)
    if (autoplay) await this.play()
  }

  // ---------- Steuerung ----------
  async playQueue(ids: string[], start = 0, opts: { shuffle?: boolean } = {}) {
    if (!ids.length) return
    const shuffle = opts.shuffle ?? this.state.shuffle
    const startId = ids[start] ?? ids[0]
    let queue = [...ids]
    let index = Math.max(0, start)
    if (shuffle) {
      // "Zufallswiedergabe"-Button: komplett zufällig; angetippter Song bei aktivem Shuffle: dieser zuerst
      queue = opts.shuffle ? shuffled(ids) : [startId, ...shuffled(ids.filter((_, i) => i !== start))]
      index = 0
    }
    this.failStreak = 0
    this.set({ queue, originalQueue: [...ids], shuffle })
    await this.load(index, true)
  }

  async play() {
    if (this.state.index < 0) return
    if (!this.el.src) return this.load(this.state.index, true, this.state.position)
    await this.ensureEq()
    try {
      if (this.ctx?.state === 'suspended' || (this.ctx?.state as string) === 'interrupted') await this.ctx!.resume()
      await this.el.play()
    } catch (e) {
      if ((e as Error).name !== 'AbortError') this.set({ playing: false, buffering: false })
    }
  }
  pause() {
    this.el.pause()
  }
  toggle() {
    return this.state.playing ? this.pause() : this.play()
  }
  seek(t: number) {
    if (!Number.isFinite(t)) return
    try { this.el.currentTime = Math.max(0, Math.min(t, this.state.duration || t)) } catch { /* ignore */ }
    this.set({ position: t })
    this.updatePositionState()
  }

  async next(auto = false) {
    const { queue, index, repeat } = this.state
    if (!queue.length) return
    let n = index + 1
    if (n >= queue.length) {
      if (repeat === 'all' || !auto) n = 0
      else {
        // Ende der Warteschlange
        this.pause()
        this.seek(0)
        return
      }
    }
    await this.load(n, true)
  }
  async prev() {
    if (this.el.currentTime > 3 || this.state.index <= 0) {
      if (this.state.index <= 0 && this.state.repeat === 'all' && this.el.currentTime <= 3 && this.state.queue.length > 1)
        return this.load(this.state.queue.length - 1, true)
      this.seek(0)
      return this.play()
    }
    await this.load(this.state.index - 1, true)
  }
  private onEnded() {
    if (this.state.repeat === 'one') {
      this.el.currentTime = 0
      void this.el.play()
      return
    }
    void this.next(true)
  }
  jumpTo(i: number) {
    return this.load(i, true)
  }

  toggleShuffle() {
    const { shuffle, queue, index, originalQueue } = this.state
    const cur = queue[index]
    if (!shuffle) {
      const rest = shuffled(queue.filter((_, i) => i !== index))
      this.set({ shuffle: true, originalQueue: [...queue], queue: cur ? [cur, ...rest] : rest, index: cur ? 0 : -1 })
    } else {
      const base = originalQueue.length ? originalQueue : queue
      this.set({ shuffle: false, queue: [...base], index: cur ? base.indexOf(cur) : -1 })
    }
    void this.save()
  }
  cycleRepeat() {
    const order: RepeatMode[] = ['off', 'all', 'one']
    this.set({ repeat: order[(order.indexOf(this.state.repeat) + 1) % 3] })
    void this.save()
  }
  setVolume(v: number) {
    this.el.volume = v
    this.set({ volume: v })
  }

  // ---------- Warteschlange ----------
  playNext(ids: string[]) {
    const { queue, index, originalQueue } = this.state
    if (index < 0) return this.playQueue(ids)
    const q = [...queue]
    q.splice(index + 1, 0, ...ids)
    this.set({ queue: q, originalQueue: [...originalQueue, ...ids] })
    void this.save()
  }
  addToQueue(ids: string[]) {
    if (this.state.index < 0) return this.playQueue(ids)
    this.set({ queue: [...this.state.queue, ...ids], originalQueue: [...this.state.originalQueue, ...ids] })
    void this.save()
  }
  removeFromQueue(i: number) {
    const { queue, index } = this.state
    if (i === index) return
    const q = [...queue]
    const [removed] = q.splice(i, 1)
    const oq = [...this.state.originalQueue]
    const oi = oq.indexOf(removed)
    if (oi >= 0) oq.splice(oi, 1)
    this.set({ queue: q, originalQueue: oq, index: i < index ? index - 1 : index })
    void this.save()
  }
  moveInQueue(from: number, to: number) {
    const { queue, index } = this.state
    if (to < 0 || to >= queue.length) return
    const q = [...queue]
    const [x] = q.splice(from, 1)
    q.splice(to, 0, x)
    let ni = index
    if (from === index) ni = to
    else if (from < index && to >= index) ni--
    else if (from > index && to <= index) ni++
    this.set({ queue: q, index: ni })
    void this.save()
  }
  /** Nach Löschen von Songs: Warteschlange bereinigen. */
  prune() {
    const lib = getLibrary().tracks
    const cur = this.state.queue[this.state.index]
    const queue = this.state.queue.filter((id) => lib.has(id))
    if (queue.length === this.state.queue.length) return
    const originalQueue = this.state.originalQueue.filter((id) => lib.has(id))
    if (cur && !lib.has(cur)) {
      this.el.pause()
      this.el.removeAttribute('src')
      this.set({ queue, originalQueue, index: queue.length ? Math.min(this.state.index, queue.length - 1) : -1, playing: false, position: 0 })
      if (queue.length) void this.load(this.state.index, false)
    } else this.set({ queue, originalQueue, index: cur ? queue.indexOf(cur) : -1 })
    void this.save()
  }

  // ---------- Equalizer (Web Audio) ----------
  /** Erst bei Bedarf aufbauen: Web Audio kann unter iOS die Hintergrundwiedergabe beeinträchtigen. */
  private async ensureEq() {
    const eq = getSettings().eq
    if (!this.ctx && eq.enabled) {
      const AC = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext
      if (!AC) return
      this.ctx = new AC()
      const src = this.ctx.createMediaElementSource(this.local)
      const mk = (type: BiquadFilterType, f: number, q = 1) => {
        const n = this.ctx!.createBiquadFilter()
        n.type = type
        n.frequency.value = f
        n.Q.value = q
        return n
      }
      this.filters = [mk('lowshelf', 110), ...EQ_FREQS.map((f) => mk('peaking', f, 1.1)), mk('highshelf', 7000)]
      let node: AudioNode = src
      for (const f of this.filters) {
        node.connect(f)
        node = f
      }
      node.connect(this.ctx.destination)
    }
    this.applyEq()
  }
  applyEq() {
    if (!this.filters.length) {
      if (getSettings().eq.enabled && this.state.playing) void this.ensureEq()
      return
    }
    const eq = getSettings().eq
    const on = eq.enabled
    this.filters[0].gain.value = on ? eq.bass : 0
    EQ_FREQS.forEach((_, i) => (this.filters[i + 1].gain.value = on ? eq.bands[i] ?? 0 : 0))
    this.filters[this.filters.length - 1].gain.value = on ? eq.treble : 0
  }
  get eqActive() {
    return !!this.ctx
  }
  get eqAppliesToCurrent() {
    return this.el === this.local
  }

  // ---------- Sperrbildschirm / AirPods / Bluetooth ----------
  private setupMediaSession() {
    const ms = navigator.mediaSession
    if (!ms) return
    const h = (a: MediaSessionAction, fn: MediaSessionActionHandler) => {
      try { ms.setActionHandler(a, fn) } catch { /* nicht unterstützt */ }
    }
    h('play', () => void this.play())
    h('pause', () => this.pause())
    h('nexttrack', () => void this.next())
    h('previoustrack', () => void this.prev())
    h('seekto', (d) => d.seekTime != null && this.seek(d.seekTime))
    h('seekbackward', (d) => this.seek(this.el.currentTime - (d.seekOffset || 10)))
    h('seekforward', (d) => this.seek(this.el.currentTime + (d.seekOffset || 10)))
    h('stop', () => this.pause())
  }
  private async updateMediaSession(t: Track) {
    const ms = navigator.mediaSession
    if (!ms || typeof MediaMetadata === 'undefined') return
    let art = t.coverId ? coverUrlSync(t.coverId) ?? (await loadCoverUrl(t.coverId)) : undefined
    if (!art && t.artworkUrl) art = t.artworkUrl
    ms.metadata = new MediaMetadata({
      title: t.title,
      artist: t.artist,
      album: t.album,
      artwork: art ? [{ src: art, sizes: '600x600', type: 'image/jpeg' }] : [{ src: `${import.meta.env.BASE_URL}icons/icon-512.png`, sizes: '512x512', type: 'image/png' }],
    })
  }
  private updatePositionState() {
    const ms = navigator.mediaSession
    const d = finite(this.el.duration)
    if (!ms?.setPositionState || !d) return
    try {
      ms.setPositionState({ duration: d, position: Math.min(this.el.currentTime, d), playbackRate: this.el.playbackRate || 1 })
    } catch { /* ignore */ }
  }
}

const finite = (n: number) => (Number.isFinite(n) ? n : 0)

export const player = new Player()

export function usePlayer() {
  return useSyncExternalStore(player.subscribe, () => player.state)
}
