"""Procedurally generated sound effects and fallback background music (no third-party audio needed).
Your own licensed music in assets/music/ is used instead when present."""
import numpy as np

SR = 48000
rng = np.random.default_rng(7)


def _env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))


def _lowpass(x, k):
    k = max(1, int(k))
    return np.convolve(x, np.ones(k) / k, mode="same")


def whoosh(d=0.45):
    n = int(d * SR)
    noise = rng.standard_normal(n)
    # sweep: blend of progressively less low-passed noise -> rising "air" sound
    a = _lowpass(noise, 40)
    b = noise - _lowpass(noise, 6)
    mix = np.linspace(0, 1, n)
    x = a * (1 - mix) + b * mix * 0.6
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return (x * env / (np.abs(x).max() + 1e-9) * 0.55).astype(np.float32)


def hit(d=0.9):
    n = int(d * SR)
    t = np.arange(n) / SR
    f = 40 + 90 * np.exp(-t * 18)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4.5)
    click = rng.standard_normal(n) * np.exp(-t * 60) * 0.35
    x = np.tanh((boom + click) * 1.6)
    return (x / np.abs(x).max() * 0.8).astype(np.float32)


def riser(d=2.2):
    n = int(d * SR)
    t = np.arange(n) / SR
    f = 180 * (12 ** (t / d))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35
    noise = (rng.standard_normal(n) - _lowpass(rng.standard_normal(n), 8)) * 0.4
    env = (t / d) ** 2.2
    x = (tone + noise) * env
    return (x / np.abs(x).max() * 0.6).astype(np.float32)


def pop(d=0.12):
    n = int(d * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * (900 - 2500 * t) * t) * np.exp(-t * 40)
    return (x * 0.5).astype(np.float32)


# ---------------- music ----------------

NOTES = {"A2": 110.0, "C3": 130.81, "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.0,
         "A3": 220.0, "B3": 246.94, "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23,
         "G4": 392.0, "A4": 440.0, "C5": 523.25, "E5": 659.25}


def _piano(freq, d):
    n = int(d * SR)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * freq * k * t) * (0.6 ** (k - 1)) * np.exp(-t * (1.2 + k * 0.9)) for k in range(1, 6))
    return x * np.minimum(1, t / 0.004)


def piano_music(total: float, bpm: float = 72) -> np.ndarray:
    """Slow, moody piano arpeggios in A minor (Am - F - C - G / Am - F - E - Am)."""
    beat = 60 / bpm
    prog = [["A2", "E3", "A3", "C4", "E4", "C4"], ["F3", "C4", "F4", "A4", "C5", "A4"],
            ["C3", "G3", "C4", "E4", "G4", "E4"], ["G3", "D4", "G4", "B3", "D4", "G4"],
            ["A2", "E3", "A3", "C4", "E4", "C4"], ["F3", "C4", "F4", "A4", "C5", "A4"],
            ["E3", "B3", "E4", "G4", "B3", "E4"], ["A2", "E3", "A3", "C4", "E4", "A4"]]
    n = int((total + 3) * SR)
    out = np.zeros(n)
    step = beat / 2
    t, i = 0.0, 0
    while t < total + 1:
        chord = prog[(i // 6) % len(prog)]
        note = chord[i % 6]
        s = int(t * SR)
        tone = _piano(NOTES[note], 2.5) * (0.9 if i % 6 == 0 else 0.55)
        e = min(n, s + tone.size)
        out[s:e] += tone[: e - s]
        t += step
        i += 1
    out = out[: int(total * SR)]
    return (out / (np.abs(out).max() + 1e-9) * 0.5).astype(np.float32)


def pulse_music(total: float, bpm: float = 100) -> np.ndarray:
    """Dark suspense pulse: sub bass drone + kick + ticking hi-hat."""
    n = int(total * SR)
    t = np.arange(n) / SR
    drone = (np.sin(2 * np.pi * 55 * t) + 0.5 * np.sin(2 * np.pi * 82.4 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * t))
    out = drone * 0.25
    beat = 60 / bpm
    k = hit(0.5) * 0.9
    hh = (rng.standard_normal(int(0.05 * SR)) * np.exp(-np.arange(int(0.05 * SR)) / SR * 90) * 0.15).astype(np.float32)
    bt = 0.0
    while bt < total:
        s = int(bt * SR)
        e = min(n, s + k.size)
        out[s:e] += k[: e - s]
        for half in (0.5,):
            s2 = int((bt + beat * half) * SR)
            e2 = min(n, s2 + hh.size)
            if s2 < n:
                out[s2:e2] += hh[: e2 - s2]
        bt += beat
    return (out / (np.abs(out).max() + 1e-9) * 0.5).astype(np.float32)
