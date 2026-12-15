import json, numpy as np, soundfile as sf, subprocess, os
D = '/tmp/claude-0/s/181962202635/scratchpad/bear_ru'
SR = 44100
TL = json.load(open(f'{D}/web/timeline.json'))
N = int((TL['total'] + 0.05) * SR)
vo = np.zeros(N); fx = np.zeros(N)

def load(path):
    a, sr = sf.read(path)
    if a.ndim > 1: a = a.mean(1)
    if sr != SR:
        tmp = '/tmp/claude-0/s/181962202635/scratchpad/_rs.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-ar', str(SR), '-ac', '1', tmp], check=True)
        a, _ = sf.read(tmp)
    return a

def place(buf, a, t, g=1.0):
    s = int(round(t * SR));
    if s < 0: a = a[-s:]; s = 0
    e = min(N, s + len(a)); buf[s:e] += a[:e - s] * g

# shout processing for BOMBOCLAAT: pitch up + drive
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{D}/audio/vo/l20.wav', '-af',
                'rubberband=pitch=1.12:tempo=0.85,volume=2.2,asoftclip=type=tanh,aecho=0.8:0.5:35:0.18', '-ar', str(SR),
                f'{D}/audio/l20_shout.wav'], check=True)

S = {s['id']: s for s in TL['shots']}
for s in TL['shots']:
    path = f'{D}/audio/l20_shout.wav' if s['id'] == 'l20' else f"{D}/audio/vo/{s['id']}.wav"
    a = load(path)
    trim = s['trim'] if s['id'] != 'l20' else 0.0
    if s['id'] == 'l20':  # find onset in processed file
        thr = 0.02 * np.abs(a).max(); trim = np.argmax(np.abs(a) > thr) / SR
    place(vo, a[int(trim * SR):], s['lineStart'], 1.0)

def fxat(name, sid, ts, g):
    place(fx, load(f'{D}/audio/sfx/{name}.wav'), S[sid]['start'] + ts, g)

s8 = S['l08']; fxat('click', 'l08', s8['lineStart'] - s8['start'] + s8['lineDur'] + 0.0, 0.55)
fxat('ting', 'l05', 0.78, 0.30)
fxat('tiptoe', 'l09', 0.0, 0.42)
fxat('clink', 'l10', 0.33, 0.30)
fxat('aah', 'l10', 0.38, 0.22)
fxat('whoosh', 'l12', 0.85, 0.25)
fxat('glug', 'l13', 0.3, 0.38)
fxat('gulp', 'l13', 1.28, 0.6)
fxat('slide', 'l13', 1.36, 0.20)
fxat('boing', 'l13', 2.08, 0.35)
fxat('birds', 'l15', 0.0, 0.22)
fxat('clink_lo', 'l15', 1.15, 0.28)
fxat('whoosh', 'l20', 0.0, 0.35)
fxat('kettle', 'l20', 0.35, 0.16)

sf.write(f'{D}/audio/vo_raw.wav', vo.astype(np.float32), SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{D}/audio/vo_raw.wav', '-af', 'rubberband=pitch=0.95:formant=preserved', '-ar', str(SR), f'{D}/audio/vo_low.wav'], check=True)
vo2, _ = sf.read(f'{D}/audio/vo_low.wav'); vo = np.zeros(N); vo[:min(N, len(vo2))] = vo2[:N]
mix = vo + fx
sf.write(f'{D}/audio/mix_raw.wav', mix.astype(np.float32), SR)
# loudness normalize to -15 LUFS (TikTok-style), true peak -1
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{D}/audio/mix_raw.wav', '-af',
                'highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-15:TP=-1.0:LRA=9',
                '-ar', '48000', f'{D}/audio/mix.wav'], check=True)
print('mixed', round(N / SR, 2), 's')
