"""Baut das Epstein-Kurzvideo im Stil der analysierten Vorlage.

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
    "jung": "ep2006", "alt": "ep2013", "coa": "doj",
}
# (Anzeige-/Piper-Text, Shots). ElevenLabs-Text steht in tts_text.txt (Jahreszahlen ausgeschrieben).
SEGMENTS = [
    ("Er bewegte sich unter den Mächtigsten der Welt. Hinter der Fassade: Missbrauch.", [
        ("title", dict(word=("EP", "STEIN"), img="alt")),
        ("kw", dict(text="FASSADE", img="alt", lit=False)),
    ]),
    ("Jeffrey Edward Epstein. Geboren am 20. Januar 1953 in Brooklyn, New York.", [
        ("name", dict(text="JEFFREY\nEPSTEIN", sub="geb. 20. Januar 1953", img="alt", lit=False)),
        ("num", dict(text="1953")),
        ("place", dict(text="BROOKLYN", img="coney", sub="Coney Island, New York")),
    ]),
    ("Ohne Studienabschluss unterrichtet er Mathematik an einer Eliteschule in Manhattan.", [
        ("kw", dict(text="KEIN ABSCHLUSS", img="jung", lit=False)),
        ("kw", dict(text="LEHRER", sub="Dalton School, 1974 – 1976", img="jung", lit=True)),
    ]),
    ("1976 holt ihn die Investmentbank Bear Stearns. Vier Jahre später ist er Partner.", [
        ("num", dict(text="1976")),
        ("place", dict(text="BEAR\nSTEARNS", img="bearstearns", sub="Investmentbank, New York", size=200)),
        ("kw", dict(text="PARTNER", img="jung", lit=True)),
    ]),
    ("1982 gründet er seine eigene Firma. Kunden nimmt er angeblich nur ab einer Milliarde Dollar.", [
        ("num", dict(text="1982")),
        ("kw", dict(text="EIGENE FIRMA", img="jung", lit=False)),
        ("kw", dict(text="1 MILLIARDE $", sub="Mindestvermögen der Kunden", img="jung", lit=True)),
    ]),
    ("Er besitzt eines der größten Privathäuser Manhattans, eine Villa in Palm Beach und eine eigene Insel in der Karibik.", [
        ("place", dict(text="MANHATTAN", img="townhouse", sub="Upper East Side, 71. Straße")),
        ("place", dict(text="PALM BEACH", img="palmbeach", sub="Florida")),
        ("place", dict(text="LITTLE\nST. JAMES", img="insel", sub="Amerikanische Jungferninseln", size=200, gamma=0.8)),
    ]),
    ("Er umgibt sich mit Milliardären, Politikern und Royals.", [
        ("kw", dict(text="MILLIARDÄRE", img="jung", lit=False)),
        ("kw", dict(text="POLITIKER", img="jung", lit=True)),
        ("kw", dict(text="ROYALS", img="jung", lit=False)),
    ]),
    ("2005 meldet eine Frau der Polizei in Palm Beach: Ihre vierzehnjährige Stieftochter wurde in seinem Haus missbraucht. Ermittler finden über dreißig weitere mutmaßliche Opfer.", [
        ("num", dict(text="2005")),
        ("card", dict(src="Chronik · März 2005",
                      head="Polizei Palm Beach ermittelt\ngegen Jeffrey Epstein.", img="jung")),
        ("kw", dict(text="14 JAHRE", img="jung", lit=False)),
        ("place", dict(text="PALM BEACH", img="palmbeach", sub="Ermittlungen 2005 – 2006")),
        ("kw", dict(text="30+ OPFER", sub="laut FBI", img="jung", lit=False)),
    ]),
    ("2008 kommt er mit einem Deal davon. Statt Bundesanklage: dreizehn Monate Haft. Tagsüber darf er ins Büro.", [
        ("num", dict(text="2008")),
        ("photo", dict(img="raw/npa.jpg", text="DEAL", sub="Nichtverfolgungs-Abkommen")),
        ("kw", dict(text="13 MONATE", img="jung", lit=False)),
        ("kw", dict(text="FREIGANG", sub="bis zu 12 Stunden täglich", img="jung", lit=True)),
    ]),
    ("Er ist nun registrierter Sexualstraftäter. Doch sein Leben geht weiter, als wäre nichts gewesen.", [
        ("kw", dict(text="SEXUAL-\nSTRAFTÄTER", img="alt", lit=False, size=200)),
        ("kw", dict(text="ALS WÄRE\nNICHTS", img="alt", lit=True, size=200)),
    ]),
    ("2018 deckt die Journalistin Julie K. Brown im Miami Herald den Deal auf.", [
        ("num", dict(text="2018")),
        ("card", dict(src="Chronik · November 2018",
                      head="Miami Herald deckt den geheimen\nDeal der Staatsanwaltschaft auf.", img="alt")),
        ("kw", dict(text="ENTHÜLLUNG", img="alt", lit=True)),
    ]),
    ("Am 6. Juli 2019 wird er am Flughafen Teterboro festgenommen. Vorwurf: Sexhandel mit Minderjährigen.", [
        ("num", dict(text="06.07.2019", size=300)),
        ("place", dict(text="TETERBORO", img="teterboro", sub="Festnahme nach Landung aus Paris")),
        ("kw", dict(text="SEXHANDEL", img="alt", lit=False)),
        ("place", dict(text="ANKLAGE", img="gericht", sub="Bundesgericht, Manhattan")),
    ]),
    ("Der Arbeitsminister, der ihm damals als Staatsanwalt den Deal gab, tritt zurück.", [
        ("coa", dict(text="ACOSTA", size=280)),
        ("kw", dict(text="RÜCKTRITT", sub="Arbeitsminister, Juli 2019", img="alt", lit=True)),
    ]),
    ("Am 10. August 2019 wird er tot in seiner Zelle gefunden.", [
        ("num", dict(text="10.08.2019", size=300)),
        ("place", dict(text="ZELLE", img="mcc", sub="Metropolitan Correctional Center", size=300)),
        ("kw", dict(text="TOT", img="alt", lit=False, size=330)),
    ]),
    ("Offiziell: Suizid. Doch die Wärter schliefen, und eine Kamera zeichnete nicht auf. Viele glauben bis heute nicht daran.", [
        ("kw", dict(text="SUIZID", sub="offizieller Befund", img="alt", lit=False)),
        ("kw", dict(text="WÄRTER", sub="schliefen im Dienst", img="alt", lit=True)),
        ("kw", dict(text="KAMERA", sub="keine Aufzeichnung", img="alt", lit=False)),
        ("kw", dict(text="ZWEIFEL", img="alt", lit=True)),
    ]),
    ("Seine Vertraute Ghislaine Maxwell wird 2021 schuldig gesprochen. Zwanzig Jahre Haft.", [
        ("num", dict(text="2021")),
        ("coa", dict(text="MAXWELL", size=280)),
        ("num", dict(text="20 JAHRE")),
    ]),
    ("2025 beschließt der US-Kongress, die Epstein-Akten offenzulegen.", [
        ("num", dict(text="2025")),
        ("photo", dict(img="raw/fbimemo.jpg", text="AKTEN", sub="FBI-Memo, Juli 2025")),
        ("coa", dict(text="OFFENLEGUNG", size=200)),
    ]),
    ("Ein Mann. Ein Netzwerk. Und viele offene Fragen.", [
        ("kw", dict(text="EIN MANN", img="alt", lit=True)),
        ("kw", dict(text="EIN NETZWERK", img="alt", lit=False)),
        ("title", dict(word=("EP", "STEIN"), img="alt")),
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

PSCALE = {"jung": 0.86, "alt": 0.80}  # Kopf-Aufnahmen kleiner, sonst abgeschnitten

def place_person(canvas, key, lit, side="left", scale=1.08, sil=False):
    im = cutout(key)
    h = int(H * scale * PSCALE.get(key, 1.0)); w = int(im.width * h / im.height)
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
        draw_text(img, a, W * 0.36, H * 0.40, 400, anchor="rm")
        draw_text(img, b, W * 0.64, H * 0.40, 400, anchor="lm")
        arr = np.asarray(img).astype(np.float32)
        place_person(arr, p["img"], True, side="center", scale=0.95)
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
        pw = int(W * 0.5)
        if ww >= pw:
            ph = ph.crop(((ww - pw) // 2, 0, (ww - pw) // 2 + pw, hh)); x0 = 0
        else:
            x0 = (pw - ww) // 2  # schmales Dokument: mittig, Rest bleibt rot
        lum = (np.asarray(ph).astype(np.float32) / 255) ** 1.4 * 0.9
        _composite(c, lum, np.ones_like(lum), x0, 0)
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
                    A("build/epstein_video.mp4")], check=True)
    print("fertig:", A("build/epstein_video.mp4"))

if __name__ == "__main__":
    main()
