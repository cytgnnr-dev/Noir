import json, sys, numpy as np, soundfile as sf
sys.path.insert(0, '/tmp/claude-0/s/181962202635/scratchpad/croc_ru')
from lines import LINES
AUD = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/181962202635/scratchpad/croc_ru/audio/vo'
FPS = 30
# per-shot timing: lead before line starts, tail after line ends
LEAD = {'l01': 0.35, 'l05': 0.1, 'l08': 0.1, 'l15': 0.9, 'l20': 0.55}
TAIL = {'l05': 0.75, 'l08': 0.55, 'l09': 0.7, 'l10': 0.8, 'l12': 0.35, 'l13': 1.0, 'l14': 0.8, 'l19': 0.75, 'l20': 1.5}
DEFAULT_LEAD, DEFAULT_TAIL = 0.08, 0.42
shots, t = [], 0.0
for lid, cap, _ in LINES:
    a, sr = sf.read(f'{AUD}/{lid}.wav')
    if a.ndim > 1: a = a.mean(1)
    # trim silence to find real speech bounds
    thr = 0.02 * np.abs(a).max()
    idx = np.where(np.abs(a) > thr)[0]
    s0, s1 = idx[0] / sr, idx[-1] / sr
    lead = LEAD.get(lid, DEFAULT_LEAD); tail = TAIL.get(lid, DEFAULT_TAIL)
    dur = lead + (s1 - s0) + tail
    # mouth envelope per frame (relative to speech start)
    hop = sr // FPS
    seg = a[int(s0 * sr):int(s1 * sr) + hop]
    env = [float(np.sqrt(np.mean(seg[i:i + hop] ** 2))) for i in range(0, len(seg), hop)]
    m = max(env) or 1
    env = [round(min(1, e / m * 1.3), 3) for e in env]
    # longest internal pause (for quote starts / caption splits)
    e = np.array(env); low = e < 0.12; best = (0, 0); i = 0
    while i < len(low):
        if low[i]:
            j = i
            while j < len(low) and low[j]: j += 1
            if i > 2 and j < len(low) - 2 and j - i > best[1] - best[0]: best = (i, j)
            i = j
        else: i += 1
    SPL = json.load(open(f'{AUD}/splits.json'))
    split = round(SPL[lid] - s0, 3) if lid in SPL else 0.0
    caps = None
    if lid == 'l19': caps = [[0, 'Babushka smile.'], [split, '“Whole jar horseradish.”']]
    shots.append(dict(split=split, caps=caps, id=lid, caption=cap, start=round(t, 4), dur=round(dur, 4), lineStart=round(t + lead, 4),
                      lineDur=round(s1 - s0, 4), trim=round(s0, 4), env=env))
    t += dur
json.dump(dict(fps=FPS, total=round(t, 4), shots=shots), open('/tmp/claude-0/s/181962202635/scratchpad/croc_ru/web/timeline.json', 'w'), ensure_ascii=False)
print('total', round(t, 2), 'frames', int(round(t * FPS)))
for s in shots: print(s['id'], s['start'], s['dur'], s['split'], s['caption'])
