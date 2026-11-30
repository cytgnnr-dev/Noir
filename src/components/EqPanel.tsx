import { player } from '../lib/player'
import { EQ_FREQS, EQ_PRESETS, updateSettings, useSettings } from '../lib/settings'
import type { EqSettings } from '../lib/types'
import { isIOS } from '../lib/ui'

export function EqPanel() {
  const { eq } = useSettings()
  const set = async (p: Partial<EqSettings>) => {
    await updateSettings({ eq: { ...eq, ...p } })
    player.applyEq()
  }
  const label = (f: number) => (f >= 1000 ? `${f / 1000}k` : `${f}`)
  return (
    <div className="px-5 pb-4 space-y-5">
      <label className="flex items-center justify-between">
        <span>
          <span className="block">Equalizer aktiv</span>
          <span className="block text-xs text-mute">Wirkt auf lokal gespeicherte Songs</span>
        </span>
        <input type="checkbox" role="switch" className="w-12 h-7 accent-[var(--color-accent)]" checked={eq.enabled}
          onChange={(e) => set({ enabled: e.target.checked })} aria-label="Equalizer aktiv" />
      </label>
      {isIOS() && (
        <p className="text-xs text-mute bg-s3/60 rounded-xl p-3 leading-relaxed">
          Hinweis für iPhone: Der Equalizer nutzt die Web Audio API. Auf iOS kann das die Wiedergabe bei gesperrtem
          Bildschirm stoppen. Wenn du viel im Hintergrund hörst, lass ihn aus. Nach dem Ausschalten wirkt er neutral;
          für reine Hintergrund-Stabilität die App einmal neu öffnen.
        </p>
      )}
      <div className={eq.enabled ? '' : 'opacity-40 pointer-events-none'}>
        <div className="flex gap-2 overflow-x-auto no-scrollbar -mx-5 px-5 pb-1">
          {Object.keys(EQ_PRESETS).map((name) => (
            <button key={name} onClick={() => set({ preset: name, bands: EQ_PRESETS[name] })}
              className={`press shrink-0 rounded-full px-3.5 py-1.5 text-sm border ${eq.preset === name ? 'bg-fg text-black border-fg' : 'border-line text-mute'}`}>
              {name}
            </button>
          ))}
        </div>
        <div className="flex justify-between mt-5">
          {EQ_FREQS.map((f, i) => (
            <div key={f} className="flex flex-col items-center gap-2">
              <span className="text-[11px] text-mute tabular-nums">{eq.bands[i] > 0 ? '+' : ''}{eq.bands[i]}</span>
              <input type="range" className="vslider" min={-12} max={12} step={1} value={eq.bands[i]} aria-label={`${label(f)} Hz`}
                onChange={(e) => { const bands = [...eq.bands]; bands[i] = Number(e.target.value); void set({ bands, preset: 'Eigene' }) }} />
              <span className="text-[11px] text-mute">{label(f)}</span>
            </div>
          ))}
        </div>
        {(['bass', 'treble'] as const).map((k) => (
          <label key={k} className="block mt-5">
            <span className="flex justify-between text-sm"><span>{k === 'bass' ? 'Bass' : 'Höhen'}</span><span className="text-mute tabular-nums">{eq[k] > 0 ? '+' : ''}{eq[k]} dB</span></span>
            <input type="range" min={-12} max={12} step={1} value={eq[k]} className="w-full accent-[var(--color-accent)]"
              onChange={(e) => set({ [k]: Number(e.target.value) })} aria-label={k === 'bass' ? 'Bass' : 'Höhen'} />
          </label>
        ))}
        <button className="mt-4 text-sm text-mute underline" onClick={() => set({ bands: [0, 0, 0, 0, 0], bass: 0, treble: 0, preset: 'Flach' })}>Zurücksetzen</button>
      </div>
    </div>
  )
}
