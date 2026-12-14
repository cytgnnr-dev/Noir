"""Baut das Putin-Kurzvideo im Stil der analysierten Vorlage.

Pipeline: Segmente (Sprechertext + Shots) -> Stimme je Segment -> Länge auf Beat-Raster
(144 BPM) runden -> Shots gleichmäßig auf Beats verteilen -> Frames rendern -> Mix.

Stimme: voices/seg_XX.wav wird genutzt, falls vorhanden (z.B. ElevenLabs).
Sonst erzeugt Piper (lokal) eine Platzhalter-Stimme.
"""
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
A = lambda *p: os.path.join(ROOT, *p)
W, H, FPS = 1920, 1080, 24
BPM = 144
BEAT = 60 / BPM
RED = (226, 6, 26)
INK = (14, 6, 8)
PIPER = os.environ.get("PIPER_MODEL", "/tmp/claude-0/s/936106261454/scratchpad/piper/de-thorsten-low.onnx")

BEBAS = A("assets/fonts/BebasNeue-Regular.ttf")
INTER = A("assets/fonts/Inter.ttf")

# ---------------------------------------------------------------- Drehbuch
# Shot-Typen: title, kw, name, num, coa, card, strip, photo, black
P = {  # Freisteller
    "jung": "p5", "2012": "p2012", "2020": "p2020", "2021": "p2021",
    "2021b": "p2021b", "2024": "p2024", "medwedew": "medwedew", "sobtschak": "sobtschak",
}
SEGMENTS = [
    ("Er regiert Russland länger als jeder Herrscher seit Stalin.", [
        ("title", dict(word=("MA", "CHT"), img="2024")),
        ("kw", dict(text="SEIT STALIN", img="2024", lit=False)),
    ]),
    ("Wladimir Wladimirowitsch Putin. Geboren am 7. Oktober 1952 in Leningrad.", [
        ("name", dict(text="WLADIMIR\nPUTIN", sub="geb. 7. Oktober 1952", img="2024", lit=False)),
        ("num", dict(text="1952")),
        ("place", dict(text="LENINGRAD", img="petersburg")),
    ]),
    ("Er wächst in einer Gemeinschaftswohnung auf. Hinterhöfe. Ratten. Judo.", [
        ("kw", dict(text="KOMMUNALKA", sub="Gemeinschaftswohnung", img="jung", lit=False)),
        ("kw", dict(text="HINTERHÖFE", img="jung", lit=False)),
        ("kw", dict(text="RATTEN", img="jung", lit=False)),
        ("kw", dict(text="JUDO", img="jung", lit=True)),
    ]),
    ("1975 tritt er in den KGB ein.", [
        ("num", dict(text="1975")),
        ("place", dict(text="KGB", img="kgb", sub="Lubjanka, Moskau", size=330)),
    ]),
    ("Zehn Jahre später schickt man ihn nach Dresden, in die DDR.", [
        ("num", dict(text="1985")),
        ("place", dict(text="DRESDEN", img="dresden")),
        ("kw", dict(text="DDR", img="jung", lit=True, size=330)),
    ]),
    ("1989 fällt die Mauer. Putin verbrennt Akten.", [
        ("num", dict(text="1989")),
        ("place", dict(text="MAUER", img="mauer", sub="Berlin, November 1989")),
        ("kw", dict(text="AKTEN", img="jung", lit=False)),
    ]),
    ("Zurück in Leningrad, das bald wieder Sankt Petersburg heißt, arbeitet er für Bürgermeister Sobtschak.", [
        ("place", dict(text="SANKT\nPETERSBURG", img="petersburg", size=170)),
        ("name", dict(text="ANATOLI\nSOBTSCHAK", sub="Bürgermeister 1991 – 1996", img="sobtschak", lit=True)),
        ("kw", dict(text="RATHAUS", img="jung", lit=True)),
    ]),
    ("Dann geht alles sehr schnell. 1998: Chef des Geheimdienstes FSB. 1999: Premierminister.", [
        ("strip", dict(imgs=["jung", "2012", "2020", "2024", "2021"])),
        ("coa", dict(text="1998")),
        ("place", dict(text="FSB", img="kgb", sub="Geheimdienst, Lubjanka", size=330)),
        ("num", dict(text="1999")),
        ("kw", dict(text="PREMIER", img="jung", lit=True)),
    ]),
    ("Am 31. Dezember 1999 tritt Boris Jelzin zurück, und übergibt ihm das Land.", [
        ("card", dict(src="Chronik · 31. Dezember 1999",
                      head="Boris Jelzin tritt zurück.\nWladimir Putin wird amtierender Präsident.", img="jung")),
        ("photo", dict(img="raw/yeltsin.jpg", text="JELZIN", sub="Präsident 1991 – 1999")),
        ("kw", dict(text="ÜBERGABE", img="jung", lit=True)),
    ]),
    ("2000 wird er zum Präsidenten gewählt.", [
        ("num", dict(text="2000")),
        ("kw", dict(text="PRÄSIDENT", img="jung", lit=True)),
        ("place", dict(text="KREML", img="kreml")),
    ]),
    ("2008 verbietet die Verfassung eine dritte Amtszeit in Folge. Putin wird Premierminister, Medwedew Präsident. 2012 kehrt er zurück.", [
        ("num", dict(text="2008")),
        ("coa", dict(text="VERFASSUNG", size=190)),
        ("kw", dict(text="TANDEM", img="2012", lit=False)),
        ("name", dict(text="DMITRI\nMEDWEDEW", sub="Präsident 2008 – 2012", img="medwedew", lit=True)),
        ("num", dict(text="2012")),
        ("kw", dict(text="RÜCKKEHR", img="2012", lit=True)),
    ]),
    ("2014 annektiert Russland die Krim.", [
        ("num", dict(text="2014")),
        ("place", dict(text="KRIM", img="krim", size=330, gamma=0.6)),
    ]),
    ("2020 ändert er die Verfassung. Möglich ist nun eine Herrschaft bis 2036.", [
        ("num", dict(text="2020")),
        ("coa", dict(text="VERFASSUNG", size=190)),
        ("kw", dict(text="BIS 2036", img="2021", lit=True)),
    ]),
    ("Am 24. Februar 2022 befiehlt er den Großangriff auf die Ukraine.", [
        ("num", dict(text="24.02.2022", size=300)),
        ("card", dict(src="Chronik · 24. Februar 2022",
                      head="Russland beginnt den Großangriff\nauf die gesamte Ukraine.", img="2021b")),
        ("kw", dict(text="UKRAINE", img="2021b", lit=False)),
    ]),
    ("2023 erlässt der Internationale Strafgerichtshof Haftbefehl gegen ihn.", [
        ("num", dict(text="2023")),
        ("card", dict(src="Chronik · 17. März 2023",
                      head="Internationaler Strafgerichtshof erlässt\nHaftbefehl gegen Wladimir Putin.", img="2024")),
        ("kw", dict(text="HAFTBEFEHL", img="2024", lit=False)),
        ("place", dict(text="DEN HAAG", img="denhaag", sub="Internationaler Strafgerichtshof")),
    ]),
    ("2024 lässt er sich für eine fünfte Amtszeit bestätigen.", [
        ("num", dict(text="2024")),
        ("kw", dict(text="5. AMTSZEIT", img="2024", lit=True)),
    ]),
    ("Ein Mann. Ein Land. Seit über einem Vierteljahrhundert.", [
        ("kw", dict(text="EIN MANN", img="2024", lit=True)),
        ("coa", dict(text="EIN LAND")),
        ("title", dict(word=("PU", "TIN"), img="2024")),
    ]),
]

# ---------------------------------------------------------------- Hilfen
_font_cache = {}
def font(path, size, wght=None):
    k = (path, size, wght)
    if k not in _font_cache:
        f = ImageFont.truetype(path, size)
        if wght:
            try: f.set_variation_by_axes([14, wght]) if "Inter" in path else None
            except Exception:
                try: f.set_variation_by_axes([wght])
                except Exception: pass
        _font_cache[k] = f
    return _font_cache[k]

def background():
    """Rote Fläche mit leichtem Verlauf/Vignette wie im Original."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W * 0.35) / W) ** 2 + ((y - H * 0.3) / H) ** 2)
    k = (1.08 - 0.32 * d)[..., None]
    base = np.array(RED, np.float32)[None, None, :] * k
    return np.clip(base, 0, 255)

BG = background()

_cut = {}
def cutout(key):
    if key not in _cut:
        _cut[key] = Image.open(A("assets/cut", P.get(key, key) + ".png")).convert("RGBA")
    return _cut[key]

def tint_person(im, lit):
    """Graustufen-Person in rot multipliziert; lit=False -> fast schwarze Silhouette."""
    a = np.asarray(im).astype(np.float32)
    lum = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255
    if lit:
        lum = np.clip((lum ** 1.6) * 0.85, 0, 1)
    else:
        lum = np.clip((lum ** 2.2) * 0.16, 0, 1)
    return lum, a[..., 3] / 255

def place_person(canvas, key, lit, side="left", scale=1.08, sil=False):
    im = cutout(key)
    h = int(H * scale); w = int(im.width * h / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    lum, al = tint_person(im, lit and not sil)
    x0 = {"left": int(W * 0.06), "center": (W - w) // 2, "right": W - w - int(W * 0.05)}[side]
    y0 = H - h + int(H * 0.12)
    _composite(canvas, lum, al, x0, y0)

def _composite(canvas, lum, al, x0, y0):
    h, w = lum.shape
    cx0, cy0 = max(0, x0), max(0, y0); cx1, cy1 = min(W, x0 + w), min(H, y0 + h)
    if cx1 <= cx0 or cy1 <= cy0: return
    sl = (slice(cy0 - y0, cy1 - y0), slice(cx0 - x0, cx1 - x0))
    reg = canvas[cy0:cy1, cx0:cx1]
    l = lum[sl][..., None]; a = al[sl][..., None]
    person = BG[cy0:cy1, cx0:cx1] * l * 1.15 + np.array([10, 0, 2]) * (1 - l)
    canvas[cy0:cy1, cx0:cx1] = reg * (1 - a) + person * a

def draw_text(img, text, box_x, cy, size, anchor="lm", fnt=BEBAS, fill=INK, spacing=0.92):
    d = ImageDraw.Draw(img)
    f = font(fnt, size)
    lines = text.split("\n")
    lh = size * spacing
    y = cy - lh * (len(lines) - 1) / 2
    for ln in lines:
        d.text((box_x, y), ln, font=f, fill=fill, anchor=anchor)
        y += lh
    return y

def fit_size(text, size, maxw, fnt=BEBAS):
    while size > 60:
        f = font(fnt, size)
        if max(f.getlength(l) for l in text.split("\n")) <= maxw: return size
        size -= 6
    return size

def to_img(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

# ---------------------------------------------------------------- Shots -> Bild
def render_shot(kind, p, variant=0):
    c = BG.copy()
    if kind == "num":
        img = to_img(c)
        s = p.get("size", 420)
        s = fit_size(p["text"], s, W * 0.8)
        draw_text(img, p["text"], W / 2, H / 2, s, anchor="mm")
        return img
    if kind in ("kw", "name"):
        lit = p.get("lit", False)
        if variant % 2 == 1: lit = not lit       # Flackern hell/dunkel wie im Original
        place_person(c, p["img"], lit, sil=p.get("sil", False))
        img = to_img(c)
        if kind == "kw":
            s = fit_size(p["text"], p.get("size", 260), W * 0.40)
            draw_text(img, p["text"], W * 0.93, H * 0.43, s, anchor="rm")
            if p.get("sub"):
                draw_text(img, p["sub"], W * 0.93, H * 0.43 + s * 0.62, 34, anchor="rm", fnt=INTER, fill=(70, 8, 12))
        else:
            s = fit_size(p["text"], 170, W * 0.42)
            x = W * 0.56
            y_end = draw_text(img, p["text"], x, H * 0.45, s, anchor="lm")
            draw_text(img, p.get("sub", ""), x + 4, y_end + 10, 32, anchor="lm", fnt=INTER, fill=(70, 8, 12))
        return img
    if kind == "coa":
        im = cutout("coa"); h = int(H * 0.72); w = int(im.width * h / im.height)
        im = im.resize((w, h), Image.LANCZOS)
        lum, al = tint_person(im, True)
        x0 = int(W * 0.07) if p.get("text") else (W - w) // 2
        _composite(c, lum * 0.55, al, x0, (H - h) // 2)
        img = to_img(c)
        if p.get("text"):
            s = fit_size(p["text"], p.get("size", 300), W * 0.52)
            draw_text(img, p["text"], W * 0.93, H * 0.5, s, anchor="rm")
        return img
    if kind == "title":
        img = to_img(c)
        a, b = p["word"]
        f = font(BEBAS, 400)
        draw_text(img, a, W * 0.37, H * 0.40, 400, anchor="rm")
        draw_text(img, b, W * 0.63, H * 0.40, 400, anchor="lm")
        arr = np.asarray(img).astype(np.float32)
        place_person(arr, p["img"], True, side="center", scale=1.0)
        return to_img(arr)
    if kind == "card":
        place_person(c, p["img"], False, side="left")
        img = to_img(c).convert("RGBA")
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        x0, y0, x1, y1 = int(W * 0.5), int(H * 0.30), int(W * 0.95), int(H * 0.30) + 230
        d.rectangle((x0 + 8, y0 + 10, x1 + 8, y1 + 10), fill=(60, 0, 0, 60))
        d.rectangle((x0, y0, x1, y1), fill=(236, 30, 46, 235), outline=(255, 120, 130, 160), width=2)
        ov = ov.filter(ImageFilter.GaussianBlur(0.6))
        img = Image.alpha_composite(img, ov).convert("RGB")
        d = ImageDraw.Draw(img)
        d.text((x0 + 36, y0 + 34), p["src"], font=font(INTER, 26), fill=(120, 20, 26))
        yy = y0 + 86
        for ln in p["head"].split("\n"):
            d.text((x0 + 36, yy), ln, font=font(INTER, 38), fill=(40, 4, 8), stroke_width=1, stroke_fill=(40, 4, 8))
            yy += 52
        return img
    if kind == "strip":
        imgs = p["imgs"]; n = len(imgs); sw = W // n
        for i, k in enumerate(imgs):
            im = cutout(k); h = int(H * 0.95); w = int(im.width * h / im.height)
            im = im.resize((w, h), Image.LANCZOS)
            lum, al = tint_person(im, (i + variant) % 2 == 0)
            sub = np.zeros((H, sw, 3), np.float32) + BG[:, i * sw:(i + 1) * sw]
            tmp = c[:, i * sw:(i + 1) * sw].copy()
            # Person mittig in den Streifen
            cv = BG.copy(); _composite(cv, lum, al, i * sw + (sw - w) // 2, H - h + 60)
            c[:, i * sw:(i + 1) * sw] = cv[:, i * sw:(i + 1) * sw]
        return to_img(c)
    if kind == "photo":
        ph = Image.open(A("assets", p["img"])).convert("L")
        hh = H; ww = int(ph.width * hh / ph.height)
        ph = ph.resize((ww, hh), Image.LANCZOS)
        ph = ph.crop(((ww - int(W * 0.5)) // 2, 0, (ww - int(W * 0.5)) // 2 + int(W * 0.5), hh))
        lum = (np.asarray(ph).astype(np.float32) / 255) ** 1.4 * 0.9
        _composite(c, lum, np.ones_like(lum), 0, 0)
        img = to_img(c)
        s = fit_size(p["text"], 230, W * 0.42)
        draw_text(img, p["text"], W * 0.75, H * 0.45, s, anchor="mm")
        if p.get("sub"):
            draw_text(img, p["sub"], W * 0.75, H * 0.45 + s * 0.6, 32, anchor="mm", fnt=INTER, fill=(70, 8, 12))
        return img
    if kind == "place":
        ph = Image.open(A("assets/places", p["img"] + ".jpg")).convert("L")
        sc = max(W * 0.72 / ph.width, H / ph.height); ph = ph.resize((int(ph.width * sc), int(ph.height * sc)), Image.LANCZOS)
        ph = ph.crop((0, (ph.height - H) // 2, int(W * 0.72), (ph.height - H) // 2 + H))
        lum = (np.asarray(ph).astype(np.float32) / 255) ** p.get("gamma", 1.25) * 0.95
        x = np.arange(lum.shape[1], dtype=np.float32) / W
        al = np.clip((0.70 - x) / 0.22, 0, 1)[None, :].repeat(H, 0)
        _composite(c, lum, al, 0, 0)
        img = to_img(c)
        s = fit_size(p["text"], p.get("size", 230), W * 0.40)
        draw_text(img, p["text"], W * 0.93, H * 0.45, s, anchor="rm")
        if p.get("sub"):
            draw_text(img, p["sub"], W * 0.93, H * 0.45 + s * 0.62 * max(1, p["text"].count("\n") + 1) / 1.2, 32, anchor="rm", fnt=INTER, fill=(70, 8, 12))
        return img
    if kind == "black":
        return Image.new("RGB", (W, H), (0, 0, 0))
    raise ValueError(kind)

# ---------------------------------------------------------------- Stimme
def wav_len(path):
    with wave.open(path) as w: return w.getnframes() / w.getframerate()

def voice(i, text):
    os.makedirs(A("voices"), exist_ok=True)
    p = A("voices", f"seg_{i:02d}.wav")
    if not os.path.exists(p):
        tmp = A("voices", f"_piper_{i:02d}.wav")
        subprocess.run(["piper", "-m", PIPER, "--output_file", tmp, "--length-scale", "1.05"],
                       input=text.encode(), check=True, stderr=subprocess.DEVNULL)
        # tiefer & wärmer: Pitch leicht runter, Kompressor, etwas Raum
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af",
                        "asetrate=22050*0.94,aresample=44100,atempo=1.0638,"
                        "equalizer=f=140:t=q:w=1:g=3,acompressor=threshold=-18dB:ratio=3,"
                        "aecho=0.8:0.5:40:0.12", "-ar", "44100", "-ac", "1", p], check=True)
        os.remove(tmp)
    return p

# ---------------------------------------------------------------- Timeline
def build_timeline():
    t = 1 * BEAT  # kurzer Anlauf
    shots, voices = [], []
    for i, (text, sh) in enumerate(SEGMENTS):
        vp = voice(i, text); vl = wav_len(vp)
        beats = max(len(sh) * 2, math.ceil((vl + 0.35) / BEAT))
        voices.append((t, vp))
        # Beats auf Shots verteilen (gleichmäßig, Rest an die ersten)
        base, rest = divmod(beats, len(sh))
        tt = t
        for j, (kind, p) in enumerate(sh):
            nb = base + (1 if j < rest else 0)
            shots.append((tt, nb, kind, p))
            tt += nb * BEAT
        t += beats * BEAT
    shots.append((t, 6, "black", {}))
    total = t + 6 * BEAT
    return shots, voices, total

def main():
    out = A("build"); os.makedirs(out, exist_ok=True)
    shots, voices, total = build_timeline()
    json.dump([(round(a, 3), b, k, p) for a, b, k, p in shots], open(A("build/timeline.json"), "w"),
              ensure_ascii=False, indent=1)
    print(f"Länge {total:.1f}s, {len(shots)} Shots")
    # Musik
    subprocess.run([sys.executable, A("music.py"), f"{total + 0.5:.2f}", A("build/music.wav")], check=True)
    # Voice-Spur zusammensetzen
    sr = 44100; vt = np.zeros(int((total + 1) * sr), np.float32)
    for st, vp in voices:
        with wave.open(vp) as w:
            a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
            if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
        i = int((st + 0.12) * sr); vt[i:i + len(a)] += a[:len(vt) - i]
    vt /= max(1e-6, abs(vt).max()) / 0.95
    with wave.open(A("build/voice.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((vt * 32767).astype(np.int16).tobytes())
    # Frames rendern und direkt an ffmpeg pipen
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                            "-crf", "23", "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p", A("build/video_noaudio.mp4")], stdin=subprocess.PIPE)
    nframes = int(total * FPS)
    rng = np.random.default_rng(1)
    grain = [rng.normal(0, 3.5, (H // 2, W // 2, 1)).astype(np.float32) for _ in range(6)]
    cache = {}
    si = 0
    for fi in range(nframes):
        t = fi / FPS
        while si + 1 < len(shots) and shots[si + 1][0] <= t: si += 1
        st, nb, kind, p = shots[si]
        local = t - st
        variant = int(local / BEAT) if kind in ("kw", "name") and nb >= 3 else int(local / BEAT) if kind == "strip" else 0
        key = (si, variant)
        if key not in cache:
            cache.clear(); cache[key] = render_shot(kind, p, variant)
        img = cache[key]
        # langsamer Push-in (Ken Burns), 3 % pro Shot
        prog = local / max(BEAT, nb * BEAT)
        z = 1 + 0.03 * prog
        if z > 1.001:
            cw, ch = int(W / z), int(H / z)
            fr = img.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
        else:
            fr = img
        a = np.asarray(fr).astype(np.float32)
        if kind != "black":
            g = np.repeat(np.repeat(grain[fi % 6], 2, 0), 2, 1)
            a = a + g
            # harter Blitz auf Schnitt (1 Frame heller)
            if local < 1 / FPS: a = a * 1.06
        enc.stdin.write(np.clip(a, 0, 255).astype(np.uint8).tobytes())
        if fi % 240 == 0: print(f"frame {fi}/{nframes}", flush=True)
    enc.stdin.close(); enc.wait()
    # Mix: Musik geduckt unter der Stimme
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", A("build/video_noaudio.mp4"), "-i", A("build/music.wav"),
                    "-i", A("build/voice.wav"), "-filter_complex",
                    "[2:a]aformat=channel_layouts=stereo,volume=1.0,asplit=2[v][sc];"
                    "[1:a]volume=0.55[m];[m][sc]sidechaincompress=threshold=0.04:ratio=6:attack=15:release=300[md];"
                    "[md][v]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.0:LRA=9[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    A("build/putin_video.mp4")], check=True)
    print("fertig:", A("build/putin_video.mp4"))

if __name__ == "__main__":
    main()
