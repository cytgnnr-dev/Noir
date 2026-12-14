"""Kürzt Pausen in den ElevenLabs-Segmenten anhand der Wort-Zeitstempel und beschleunigt leicht.
Schreibt voices/seg_XX.wav und voices/words_tight.json (neue Wortzeiten)."""
import json, subprocess, numpy as np, wave, os
SR = 44100; TEMPO = 1.07
W = json.load(open("voices_el/words.json"))
os.makedirs("voices", exist_ok=True)
out_words = []
for i, words in enumerate(W):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"voices_el/seg_{i:02d}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    pieces, new, t = [], [], 0.0
    cur = 0  # Sample-Position im Original
    for j, (w, s, e) in enumerate(words):
        if j + 1 < len(words):
            nxt = words[j + 1][1]
            gap = nxt - e
            target = 0.20 if w[-1] in ".:?!," else 0.05
            if gap > target:
                cut_a = int((e + target / 2) * SR); cut_b = int((nxt - target / 2) * SR)
                pieces.append(a[cur:cut_a]); cur = cut_b
        new.append(w)
    pieces.append(a[cur:int((words[-1][2] + 0.12) * SR)])
    # Stücke mit 8 ms Crossfade verbinden und neue Wortzeiten mitführen
    fade = int(0.008 * SR); outp = pieces[0]
    for p in pieces[1:]:
        if len(outp) > fade and len(p) > fade:
            r = np.linspace(0, 1, fade, dtype=np.float32)
            outp = np.concatenate([outp[:-fade], outp[-fade:] * (1 - r) + p[:fade] * r, p[fade:]])
        else:
            outp = np.concatenate([outp, p])
    # Neue Wortzeiten: Original-Zeit minus entfernte Stille davor
    removed, k, times = 0.0, 0, []
    for j, (w, s, e) in enumerate(words):
        times.append([w, (s - removed) / TEMPO, (e - removed) / TEMPO])
        if j + 1 < len(words):
            gap = words[j + 1][1] - e; target = 0.20 if w[-1] in ".:?!," else 0.05
            if gap > target: removed += gap - target - 0.008
    out_words.append(times)
    tmp = f"voices/_t{i}.f32"; outp.astype(np.float32).tofile(tmp)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp, "-af",
                    f"atempo={TEMPO},highpass=f=60,equalizer=f=120:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1.2:g=3,"
                    "acompressor=threshold=-20dB:ratio=4:attack=5:release=80:makeup=2,alimiter=limit=0.89:level=false",
                    "-ar", str(SR), "-ac", "1", f"voices/seg_{i:02d}.wav"], check=True)
    os.remove(tmp)
# Wortzeiten linear auf die echte Dateilänge korrigieren (ElevenLabs-Endzeiten laufen leicht über)
for i, times in enumerate(out_words):
    with wave.open(f"voices/seg_{i:02d}.wav") as f: L = f.getnframes() / SR
    k = (L - 0.08) / times[-1][2]
    for t in times: t[1] *= k; t[2] *= k
json.dump(out_words, open("voices/words_tight.json", "w"), ensure_ascii=False)
for i in range(len(W)):
    with wave.open(f"voices/seg_{i:02d}.wav") as f: print(i, round(f.getnframes() / SR, 2), "s (vorher", W[i][-1][2], ")")
