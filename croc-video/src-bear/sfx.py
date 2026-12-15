import numpy as np, soundfile as sf, os
SR = 44100
OUT = '/tmp/claude-0/s/181962202635/scratchpad/bear_ru/audio/sfx'
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(3)
def t_(d): return np.arange(int(d * SR)) / SR
def env_ad(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / d)
def lp(x, a):  # one-pole lowpass
    y = np.zeros_like(x); s = 0.0; a = np.broadcast_to(a, x.shape)
    for i in range(len(x)): s += a[i] * (x[i] - s); y[i] = s
    return y
def norm(x, peak=0.9): return x / (np.abs(x).max() + 1e-9) * peak
def save(name, x): sf.write(f'{OUT}/{name}.wav', norm(x).astype(np.float32), SR)

# light switch click
n = int(0.08 * SR); x = rng.standard_normal(n) * env_ad(n, 0.0005, 0.006)
x += np.sin(2 * np.pi * 2300 * t_(0.08)) * env_ad(n, 0.0005, 0.004) * 0.6
x2 = np.concatenate([x * 0.6, np.zeros(int(0.03 * SR)), x])
save('click', x2)

# pizzicato pluck (Karplus-Strong)
def pluck(f, d=0.35, bright=0.5):
    n = int(d * SR); p = int(SR / f); buf = rng.uniform(-1, 1, p); y = np.zeros(n)
    for i in range(n):
        y[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return y * env_ad(n, 0.002, d / 3)
def tiptoe(dur, notes):
    x = np.zeros(int(dur * SR)); step = 0.24
    for i, f in enumerate(notes):
        at = int(i * step * SR); p = pluck(f) * (1 if i % 2 == 0 else 0.75)
        if at + len(p) > len(x): break
        x[at:at + len(p)] += p
    return x
save('tiptoe', tiptoe(1.95, [196, 247, 220, 262, 196, 247, 294, 196]))

# metal lid clink
def clink(d=0.6, base=1.0):
    t = t_(d); x = np.zeros_like(t)
    for f, a, dec in [(1180, 1, 0.25), (2710, 0.6, 0.15), (4130, 0.4, 0.08), (5600, 0.25, 0.05)]:
        x += a * np.sin(2 * np.pi * f * base * t) * np.exp(-t / dec)
    x += rng.standard_normal(len(t)) * np.exp(-t / 0.004) * 0.5
    return x
save('clink', clink())
save('clink_lo', clink(0.7, 0.8))

# heavenly "aah" swell (glow)
t = t_(1.8); x = np.zeros_like(t)
for f in [440, 554.37, 659.25, 880, 1108.7]:
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    x += np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
x *= np.minimum(1, t / 0.35) * np.minimum(1, (1.8 - t) / 0.7)
save('aah', x * 0.6)

# sparkle ting
t = t_(0.7)
x = np.sin(2 * np.pi * 2637 * t) * np.exp(-t / 0.18) + 0.6 * np.sin(2 * np.pi * 3951 * t) * np.exp(-t / 0.12) + 0.4 * np.sin(2 * np.pi * 5274 * t) * np.exp(-t / 0.08)
x2 = np.zeros(int(0.85 * SR)); x2[:len(x)] += x; x2[int(0.09 * SR):int(0.09 * SR) + len(x)] += 0.5 * x
save('ting', x2)

# gulp
def gulp(d=0.22, f0=320, f1=80):
    t = t_(d); f = f0 * (f1 / f0) ** (t / d)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 0.7
    x += 0.3 * np.sin(2 * np.pi * np.cumsum(2 * f) / SR) * np.sin(np.pi * t / d)
    return x
save('gulp', np.concatenate([gulp(), np.zeros(int(0.05 * SR))]))
# glug glug (bubbly)
x = np.zeros(int(1.1 * SR))
for i in range(5):
    g = gulp(0.13, 520 - i * 40, 220 - i * 20) * (0.9 - i * 0.08)
    at = int(i * 0.2 * SR); x[at:at + len(g)] += g
save('glug', x)

# slide whistle up (belly inflating) + boing
t = t_(0.75); f = 420 * (1600 / 420) ** (t / 0.75) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t))
x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / 0.05) * np.minimum(1, (0.75 - t) / 0.05)
x += 0.01 * rng.standard_normal(len(t)) * np.minimum(1, t / 0.05)
save('slide', x)
t = t_(0.6); f = 180 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t / 0.2)
x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.22)
save('boing', x)

# morning birds (tropical chirps)
x = np.zeros(int(1.4 * SR))
for i, (at, f0, f1, d) in enumerate([(0.0, 3200, 4200, 0.07), (0.1, 3300, 4300, 0.07), (0.32, 4100, 2900, 0.12), (0.55, 3600, 4600, 0.06), (0.63, 3650, 4650, 0.06), (0.71, 3700, 4700, 0.06), (0.95, 2800, 3900, 0.15)]):
    t = t_(d); f = np.linspace(f0, f1, len(t)) * (1 + 0.05 * np.sin(2 * np.pi * 60 * t))
    c = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
    s = int(at * SR); x[s:s + len(c)] += c * (0.8 if i % 2 else 1)
save('birds', x)

# kettle whistle + steam hiss (ending)
d = 2.6; t = t_(d)
f = 1900 + 500 * np.minimum(1, t / 1.2)
wh = np.sin(2 * np.pi * np.cumsum(f * (1 + 0.004 * np.sin(2 * np.pi * 7 * t))) / SR)
wh += 0.35 * np.sin(2 * 2 * np.pi * np.cumsum(f) / SR)
hiss = rng.standard_normal(len(t)); hiss = hiss - lp(hiss, 0.25)
amp = np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.5)
x = (wh * 0.6 + hiss * 0.22) * amp
save('kettle', x)
# whoosh/pop for heat rising
t = t_(0.5); n = rng.standard_normal(len(t)); x = lp(n, 0.05 + 0.3 * t / 0.5) * np.sin(np.pi * t / 0.5)
save('whoosh', x)
print('ok', sorted(os.listdir(OUT)))
