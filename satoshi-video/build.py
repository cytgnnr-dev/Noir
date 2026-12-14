"""Satoshi-Nakamoto-Kurzvideo, v2: echte Animation pro Frame statt Standbilder.

Ablauf: Stimme (voices/seg_XX.wav + words_tight.json aus voice_tighten.py) -> Shots werden auf
Wort-Zeitstempel geschnitten -> jeder Frame wird animiert gerendert (Kamera, Typing, Spin, Glitch)
-> Musik (music.py) + synthetische SFX + Stimme gemischt.
"""
import json, math, os, subprocess, sys, wave
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
A = lambda *p: os.path.join(ROOT, *p)
W, H, FPS = 1920, 1080, 30
SR = 44100
BEBAS = A("assets/fonts/BebasNeue-Regular.ttf")
INTER = A("assets/fonts/Inter.ttf")
MONO = A("assets/fonts/JetBrainsMono-Bold.ttf")
CJK = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"

INK = np.array([0.055, 0.02, 0.03], np.float32)      # fast schwarz
HOT = np.array([1.0, 0.16, 0.20], np.float32)        # leuchtrot
DIM = np.array([0.45, 0.02, 0.06], np.float32)
GENESIS_HASH = "000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f"
GENESIS_ADDR = "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"

# ---------------------------------------------------------------- Drehbuch (Wortindex -> Shot)
SEGMENTS = [
    [(0, "coin", dict(text="NEUES GELD")),
     (7, "figure", dict(text="VERSCHWUNDEN", dissolve=(0.25, 1.0)))],
    [(0, "void", dict(text="SEIN NAME", size=190)),
     (2, "title", dict(a="SATO", b="SHI", sub="NAKAMOTO")),
     (4, "figure", dict(text="KEIN\nGESICHT", face=True))],
    [(0, "num", dict(text="OKTOBER 2008")),
     (2, "laptop", dict(mode="email", fields=[("Von", "Satoshi Nakamoto"), ("An", "cryptography@metzdowd.com"),
                                               ("Betreff", "Bitcoin P2P e-cash paper")],
                        body="I've been working on a new electronic cash system that's fully peer-to-peer, with no trusted third party.")),
     (6, "paper", dict(text="9 SEITEN")),
     (8, "coin", dict(text="BITCOIN")),
     (9, "slam", dict(text="OHNE BANKEN", size=300))],
    [(0, "hash", dict(text="BLOCK #0", line=GENESIS_HASH)),
     (6, "decode", dict(lines=["The Times 03/Jan/2009", "Chancellor on brink of", "second bailout for banks"]))],
    [(0, "transfer", dict(a="SATOSHI", b="HAL FINNEY", amount="10 BTC", date="12.01.2009"))],
    [(0, "laptop", dict(mode="forum", count=500)),
     (3, "strike", dict(title="BRITISCHES ENGLISCH", pairs=[("color", "colour"), ("optimize", "optimise")])),
     (5, "torii", dict(text="ANGEBLICH", sub="laut seinem Profil")),
     (9, "place", dict(img="japan", text="JAPAN", kanji="日本"))],
    [(0, "num", dict(text="APRIL 2011")),
     (2, "laptop", dict(mode="email", fields=[("Von", "Satoshi Nakamoto")], body="I've moved on to other things.", cps=60)),
     (5, "void", dict(text="STILLE", crt=True, size=300))],
    [(0, "hash", dict(text="ADRESSEN", line=GENESIS_ADDR)),
     (3, "num", dict(count=(0, 1_000_000), fmt="~{} BTC", sub="Schätzung")),
     (7, "figure", dict(text="NIE BEWEGT", sub="seit über 15 Jahren"))],
    [(0, "void", dict(text="„ICH BIN\nSATOSHI.“", size=230)),
     (6, "num", dict(text="HIGH COURT", sub="London · März 2024", size=300)),
     (10, "slam", dict(text="NEIN.", size=520))],
    [(0, "coin", dict(text="MILLIARDEN")),
     (1, "hash", dict(text="UNBERÜHRT", line=GENESIS_ADDR)),
     (2, "figure", dict(text="LEBT ER\nNOCH?", dissolve=(0.5, 0.85)))],
    [(0, "decode", dict(lines=["Satoshi Nakamoto"], size=170)),
     (2, "hash", dict(text="CODE", line=GENESIS_HASH)),
     (4, "figure", dict(text="KEINE SPUR", dissolve=(0.15, 0.75), end=True))],
]
GAP = 0.22          # Pause zwischen Sätzen
OUTRO = 1.6

# ---------------------------------------------------------------- Grundlagen
def lut_ramp():
    """Duoton-Rampe: schwarz -> rot -> rosa-weiß."""
    x = np.linspace(0, 1, 256)
    pts = [0, 0.45, 0.8, 1.0]
    r = np.interp(x, pts, [0.015, 0.86, 1.0, 1.0]); g = np.interp(x, pts, [0.0, 0.03, 0.30, 0.78])
    b = np.interp(x, pts, [0.006, 0.08, 0.30, 0.72])
    return np.stack([r, g, b], 1).astype(np.float32)
LUT = lut_ramp()
def tint(l): return LUT[np.clip(l * 255, 0, 255).astype(np.uint8)]

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def radial(cx, cy, r): return np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r)))
BG_RED = np.clip(np.array([0.89, 0.024, 0.10])[None, None] * (1.08 - 0.32 * np.sqrt(((xx - W * .35) / W) ** 2 + ((yy - H * .3) / H) ** 2))[..., None], 0, 1).astype(np.float32)
BG_DARK = (np.array([0.30, 0.0, 0.03])[None, None] * radial(W * 0.5, H * 0.45, W * 0.45)[..., None] + 0.012).astype(np.float32)
VIGNETTE = (0.55 + 0.45 * np.clip(1.25 - np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 1.6, 0, 1))[..., None].astype(np.float32)
SCAN = (1 - 0.05 * ((np.arange(H) // 2) % 2))[:, None, None].astype(np.float32)
_rng = np.random.default_rng(3)
GRAIN = [cv2.resize(_rng.normal(0, 0.035, (H // 2, W // 2)).astype(np.float32), (W, H))[..., None] for _ in range(8)]
FOG = cv2.GaussianBlur(_rng.random((H // 8, W // 4)).astype(np.float32), (0, 0), 9)
FOG = (FOG - FOG.min()) / (FOG.max() - FOG.min())

def ease_out(u): u = min(max(u, 0), 1); return 1 - (1 - u) ** 3
def ease_io(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)
def ease_back(u):
    u = min(max(u, 0), 1); c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2

_fc = {}
def font(path, size):
    k = (path, int(size))
    if k not in _fc: _fc[k] = ImageFont.truetype(path, int(size))
    return _fc[k]

_tc = {}
def text_mask(text, size, path=BEBAS, spacing=0.9):
    """Graustufen-Maske (float 0..1) des Textes, eng beschnitten. Gecacht."""
    k = (text, int(size), path)
    if k not in _tc:
        f = font(path, size); lines = text.split("\n"); lh = size * spacing
        wmax = int(max(f.getlength(l) for l in lines)) + 20
        hh = int(lh * (len(lines) - 1) + size * 1.25) + 20
        im = Image.new("L", (wmax, hh), 0); d = ImageDraw.Draw(im)
        for i, l in enumerate(lines):
            d.text((wmax / 2, 10 + i * lh), l, font=f, fill=255, anchor="ma")
        bb = im.getbbox() or (0, 0, 1, 1)
        _tc[k] = np.asarray(im.crop(bb)).astype(np.float32) / 255
    return _tc[k]

def fit(text, size, maxw, path=BEBAS):
    while size > 40 and text_mask(text, size, path).shape[1] > maxw: size -= 8
    return size

def blend(cv, mask, color, cx, cy, scale=1.0, alpha=1.0, anchor="c"):
    """Maske (HxW) mit Farbe auf Canvas legen. anchor: c/l/r bezogen auf cx."""
    if alpha <= 0.001: return
    m = mask
    if abs(scale - 1) > 0.005:
        m = cv2.resize(mask, (max(1, int(mask.shape[1] * scale)), max(1, int(mask.shape[0] * scale))), interpolation=cv2.INTER_LINEAR)
    h, w = m.shape
    x0 = int(cx - (w / 2 if anchor == "c" else (0 if anchor == "l" else w))); y0 = int(cy - h / 2)
    ax0, ay0, ax1, ay1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if ax1 <= ax0 or ay1 <= ay0: return
    a = m[ay0 - y0:ay1 - y0, ax0 - x0:ax1 - x0, None] * alpha
    reg = cv[ay0:ay1, ax0:ax1]
    cv[ay0:ay1, ax0:ax1] = reg * (1 - a) + np.asarray(color, np.float32) * a

def glow(cv, mask, color, cx, cy, scale=1.0, strength=0.6, radius=28, anchor="c"):
    g = np.zeros((H, W), np.float32)
    tmp = np.zeros((H, W, 3), np.float32); blend(tmp, mask, (1, 1, 1), cx, cy, scale, 1, anchor)
    g = cv2.GaussianBlur(tmp[..., 0], (0, 0), radius)
    cv += g[..., None] * np.asarray(color, np.float32) * strength

def slam_text(cv, text, size, cx, cy, t, color=INK, anchor="c", delay=0.0, glowc=None, maxw=W * 0.8):
    """Text knallt rein: Skalierung 1.5->1, Alpha 0->1 in 0.16 s."""
    size = fit(text, size, maxw)
    m = text_mask(text, size)
    u = (t - delay) / 0.16
    if u <= 0: return 0
    sc = 1 + 0.5 * (1 - ease_out(u)); al = min(1, u * 1.6)
    if glowc is not None: glow(cv, m, glowc, cx, cy, sc, 0.9 * al, 30, anchor)
    blend(cv, m, color, cx, cy, sc, al, anchor)
    return m.shape[0] * sc

def type_text(cv, text, size, x, cy, t, cps=40, color=HOT, path=MONO, delay=0.0, caret=True):
    n = int(max(0, t - delay) * cps); shown = text[:n]
    if shown:
        blend(cv, text_mask(shown, size, path), color, x, cy, 1, 1, "l")
    if caret and (n < len(text) or int(t * 2.5) % 2 == 0):
        cw = font(path, size).getlength(shown) if shown else 0
        cv[int(cy - size * 0.55):int(cy + size * 0.5), int(x + cw + 4):int(x + cw + 4 + size * 0.55)] = color
    return n

# ---------------------------------------------------------------- Assets
def load_rgba(p): return np.asarray(Image.open(A(p)).convert("RGBA")).astype(np.float32) / 255
HOOD = load_rgba("assets/cut/hood3d.png")
BTC = load_rgba("assets/cut/btc.png")
BTC_L = (0.3 * BTC[..., 0] + 0.59 * BTC[..., 1] + 0.11 * BTC[..., 2])  # Münze: Lum

def photo_lum(name, cover_w, cover_h):
    im = Image.open(A("assets", name)).convert("L")
    sc = max(cover_w / im.width, cover_h / im.height)
    im = im.resize((int(im.width * sc) + 2, int(im.height * sc) + 2), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255

_pc = {}
def cached(key, fn):
    if key not in _pc: _pc[key] = fn()
    return _pc[key]

# Laptop: statische Ebene + Bildschirmrechteck
SCR = (int(W * 0.265), int(H * 0.115), int(W * 0.735), int(H * 0.665))
def laptop_layer():
    S = 2; im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = [v * S for v in SCR]
    d.rounded_rectangle((x0 - 26 * S, y0 - 26 * S, x1 + 26 * S, y1 + 34 * S), 22 * S, fill=(18, 4, 6, 255), outline=(120, 14, 22, 255), width=2 * S)
    d.ellipse(((x0 + x1) / 2 - 5 * S, y0 - 16 * S, (x0 + x1) / 2 + 5 * S, y0 - 6 * S), fill=(40, 6, 8, 255))
    by = y1 + 34 * S
    d.polygon([(x0 - 70 * S, by + 4 * S), (x1 + 70 * S, by + 4 * S), (x1 + 170 * S, by + 64 * S), (x0 - 170 * S, by + 64 * S)], fill=(26, 5, 8, 255))
    d.line([(x0 - 70 * S, by + 4 * S), (x1 + 70 * S, by + 4 * S)], fill=(150, 20, 30, 255), width=3 * S)
    d.rounded_rectangle((x0 - 170 * S, by + 62 * S, x1 + 170 * S, by + 78 * S), 8 * S, fill=(14, 3, 5, 255))
    for r in range(4):  # Tastenreihen angedeutet
        yy_ = by + 14 * S + r * 11 * S; inset = (4 - r) * 26 * S
        d.line([(x0 - 40 * S - r * 25 * S, yy_), (x1 + 40 * S + r * 25 * S, yy_)], fill=(40, 7, 10, 255), width=2 * S)
    d.rounded_rectangle(((x0 + x1) / 2 - 120 * S, by + 50 * S, (x0 + x1) / 2 + 120 * S, by + 60 * S), 4 * S, fill=(40, 7, 10, 255))
    im = im.resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255
LAPTOP = laptop_layer()

def hex_texture():
    rng = np.random.default_rng(5); f = font(MONO, 26)
    cols, rows = 26, 70
    im = Image.new("L", (W, rows * 34), 0); d = ImageDraw.Draw(im)
    for r in range(rows):
        line = " ".join("".join(rng.choice(list("0123456789abcdef"), 4)) for _ in range(cols // 1 // 2 + 1))
        d.text((10 - (r % 3) * 40, r * 34), line, font=f, fill=int(90 + rng.integers(0, 90)))
    return np.asarray(im).astype(np.float32) / 255
HEX = hex_texture()

# ---------------------------------------------------------------- Shot-Renderer
# Jeder liefert (canvas float HxWx3, cam) mit cam = dict(zoom, cx, cy)
def r_coin(p, t, dur, rng):
    cv = BG_DARK.copy()
    cv += (radial(W * 0.32, H * 0.5, 330) * 0.45)[..., None] * HOT
    ang = 2 * math.pi * (0.55 * t + 1.6 * (1 - ease_out(t / 0.6)))
    sx = abs(math.cos(ang)); back = math.cos(ang) < 0
    size = 560
    m = cv2.resize(BTC[..., 3], (size, size)); l = cv2.resize(BTC_L, (size, size))
    w = max(6, int(size * sx))
    m = cv2.resize(m, (w, size)); l = cv2.resize(l, (w, size))
    col = tint(np.clip(l * (0.55 if back else 1.0) + 0.15, 0, 1))
    x0, y0 = int(W * 0.32 - w / 2), int(H * 0.5 - size / 2)
    reg = cv[y0:y0 + size, x0:x0 + w]; a = m[..., None]
    cv[y0:y0 + size, x0:x0 + w] = reg * (1 - a) + col * a
    # Kante der Münze (Dicke) als dunkler Streifen
    if 14 * (1 - sx) >= 3:
        cv[y0 + 40:y0 + size - 40, int(W * 0.32 + w / 2):int(W * 0.32 + w / 2 + 14 * (1 - sx))] *= 0.4
    slam_text(cv, p["text"], 250, W * 0.93, H * 0.5, t - 0.08, HOT, "r", glowc=HOT, maxw=W * 0.40)
    return cv, dict(zoom=1.0 + 0.05 * t / dur)

def hood_draw(cv, cx, bottom, height, t, dissolve=None, dur=1.0, lit=1.0, seed=0):
    hh = int(height); ww = int(HOOD.shape[1] * hh / HOOD.shape[0])
    hd = cached(("hood", hh), lambda: cv2.resize(HOOD, (ww, hh), interpolation=cv2.INTER_AREA))
    a = hd[..., 3].copy(); l = hd[..., 0] * lit
    if dissolve:
        u = ease_io((t / dur - dissolve[0]) / (dissolve[1] - dissolve[0]))
        if u > 0:
            noise = cached(("dn", hh, seed), lambda: cv2.GaussianBlur(np.random.default_rng(seed).random((hh // 6, ww // 6)).astype(np.float32), (0, 0), 1.5))
            nz = cv2.resize(noise, (ww, hh)); nz = (nz - nz.min()) / (nz.max() - nz.min() + 1e-6)
            grad = np.linspace(0.25, -0.25, hh, dtype=np.float32)[:, None]          # oben zuerst
            thr = u * 1.3 - 0.15
            keep = np.clip((nz + grad - thr) * 8, 0, 1)
            edge = np.clip(1 - np.abs(nz + grad - thr) * 14, 0, 1) * (u > 0) * (u < 1)
            a = a * keep; l = l * keep + edge * 1.4 * hd[..., 3]
            a = np.maximum(a, edge * hd[..., 3])
    col = tint(np.clip(l, 0, 1))
    x0 = int(cx - ww / 2); y0 = int(bottom - hh)
    ax0, ay0, ax1, ay1 = max(0, x0), max(0, y0), min(W, x0 + ww), min(H, y0 + hh)
    sl = (slice(ay0 - y0, ay1 - y0), slice(ax0 - x0, ax1 - x0))
    aa = a[sl][..., None]
    cv[ay0:ay1, ax0:ax1] = cv[ay0:ay1, ax0:ax1] * (1 - aa) + col[sl] * aa
    # Funken beim Auflösen
    if dissolve:
        u = (t / dur - dissolve[0]) / (dissolve[1] - dissolve[0])
        if 0 < u < 1.3:
            r = np.random.default_rng(seed + 1); n = 160
            px = r.normal(cx, ww * 0.25, n); py0 = r.uniform(y0, y0 + hh * 0.6, n); sp = r.uniform(90, 320, n)
            ph = r.uniform(0, 0.6, n)
            for i in range(n):
                tt = u * 1.6 - ph[i]
                if tt <= 0: continue
                X = int(px[i] + math.sin(tt * 6 + i) * 20); Y = int(py0[i] - sp[i] * tt)
                s = 2 + (i % 3)
                if 0 <= X < W - s and 0 <= Y < H - s:
                    cv[Y:Y + s, X:X + s] = cv[Y:Y + s, X:X + s] * 0.2 + HOT * 1.3 * max(0, 1 - tt / 1.3)

def r_figure(p, t, dur, rng):
    cv = BG_DARK.copy()
    fog = np.roll(cv2.resize(FOG, (W, H)), int(t * 40), 1)[..., None]
    cv += fog * 0.10 * HOT
    cx = W * 0.30 if p.get("text") else W * 0.5
    cv += (radial(cx, H * 0.30, 300) * 0.9)[..., None] * HOT * 0.85        # Gegenlicht hinter dem Kopf
    breath = 1 + 0.012 * math.sin(t * 2.4)
    hood_draw(cv, cx, H * 1.08, H * 1.0 * breath, t, p.get("dissolve"), dur, seed=hash(p["text"]) % 100)
    if p.get("text"):
        s = slam_text(cv, p["text"], 230, W * 0.93, H * 0.47, t - 0.1, HOT, "r", glowc=HOT, maxw=W * 0.42)
        if p.get("sub") and t > 0.35:
            type_text(cv, p["sub"], 52, W * 0.93 - font(INTER, 52).getlength(p["sub"]), H * 0.47 + s * 0.62 + 30, t - 0.35, 40, np.array([0.85, 0.25, 0.28]), INTER, caret=False)
    cam = dict(zoom=1.0 + 0.06 * ease_io(t / dur))
    if p.get("face"):
        cam = dict(zoom=1.0 + 0.15 * ease_io(t / dur), cx=W * 0.6, cy=H * 0.45)
    if p.get("end"):
        f = ease_io((t - dur + 0.6) / 0.6); cv *= (1 - f)
    return cv, cam

def r_title(p, t, dur, rng):
    cv = BG_RED.copy()
    s = 400
    # Figur steigt von unten auf
    rise = 1 - ease_out(t / 0.7)
    hood_draw(cv, W / 2, H * 1.12 + rise * 500, H * 0.95, t, lit=0.55, seed=11)
    for word, x, anc in ((p["a"], W * 0.36, "r"), (p["b"], W * 0.64, "l")):
        m = text_mask(word, s); wpx = m.shape[1]
        # Buchstaben einzeln fallen lassen
        f = font(BEBAS, s); xx0 = x - wpx if anc == "r" else x
        for i, ch in enumerate(word):
            off = f.getlength(word[:i]); cm = text_mask(ch, s)
            u = (t - 0.04 * i - (0 if anc == "r" else 0.12)) / 0.28
            if u <= 0: continue
            y = H * 0.40 - 260 * (1 - ease_back(u))
            blend(cv, cm, INK, xx0 + off + cm.shape[1] / 2, y, 1, min(1, u * 2))
    if p.get("sub") and t > 0.55:
        type_text(cv, p["sub"], 70, W / 2 - font(MONO, 70).getlength(p["sub"]) / 2, H * 0.62, t - 0.55, 20, INK, MONO)
    return cv, dict(zoom=1.0 + 0.05 * t / dur)

def r_void(p, t, dur, rng):
    cv = np.zeros((H, W, 3), np.float32) + 0.01
    fog = np.roll(cv2.resize(FOG, (W, H)), int(-t * 30), 1)[..., None]
    cv += fog * 0.06 * HOT
    st = 0.0
    if p.get("crt"):            # Bildschirm geht aus: weiße Linie kollabiert
        u = t / 0.32
        if u < 1:
            hgt = max(2, int(H * (1 - ease_out(u * 1.4))))
            wid = int(W * (1 - max(0, u - 0.6) / 0.4))
            cv[H // 2 - hgt // 2:H // 2 + hgt // 2, W // 2 - wid // 2:W // 2 + wid // 2] = np.array([1, 0.8, 0.8]) * (1 - u * 0.5)
            return cv, dict(zoom=1.0)
        st = 0.45
    m = text_mask(p["text"], fit(p["text"], p.get("size", 260), W * 0.8))
    pattern = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1]
    k = int((t - st) * 24)
    if k < 0 or (k < len(pattern) and not pattern[k]): return cv, dict(zoom=1.0)
    flick = 1.0 if k >= len(pattern) else 0.8
    glow(cv, m, HOT, W / 2, H / 2, 1, 1.1 * flick, 34)
    blend(cv, m, HOT * flick, W / 2, H / 2)
    if p.get("sub"):
        blend(cv, text_mask(p["sub"], 40, INTER), DIM * 1.5, W / 2, H / 2 + m.shape[0] / 2 + 50)
    return cv, dict(zoom=1.0 + 0.04 * t / dur)

def fmt_num(v): return f"{v:,}".replace(",", ".")

def r_num(p, t, dur, rng):
    cv = BG_RED.copy()
    # bewegtes Raster im Hintergrund
    off = int(t * 60) % 80
    cv[:, (np.arange(W) + off) % 80 < 2] *= 0.82; cv[(np.arange(H) + off) % 80 < 2] *= 0.82
    if p.get("count"):
        a, b = p["count"]; u = ease_out(t / 0.9)
        text = p["fmt"].format(fmt_num(int(a + (b - a) * u)))
    else:
        target = p["text"]; lock = (t - 0.05) / 0.35
        text = "".join(c if (not c.isalnum()) or i / max(1, len(target)) < lock else
                       rng.choice(list("0123456789") if c.isdigit() else list("ABCDEFGHKMNOPRSTUVWXZ"))
                       for i, c in enumerate(target))
    size = fit(p.get("text", text) if not p.get("count") else p["fmt"].format("1.000.000"), p.get("size", 380), W * 0.86)
    m = text_mask(text, size)
    sc = 1 + 0.25 * (1 - ease_out(t / 0.18))
    blend(cv, m, INK, W / 2, H / 2, sc)
    if p.get("sub") and t > 0.3:
        blend(cv, text_mask(p["sub"], 64, INTER), np.array([0.22, 0.0, 0.03]), W / 2, H / 2 + size * 0.55 + 40, 1, min(1, (t - 0.3) * 4))
    return cv, dict(zoom=1.0 + 0.06 * t / dur)

def r_slam(p, t, dur, rng):
    cv = BG_RED.copy()
    u = t / 0.12
    sc = 1 + 2.0 * (1 - ease_out(u))
    size = fit(p["text"], p.get("size", 400), W * 0.9)
    blend(cv, text_mask(p["text"], size), INK, W / 2, H / 2, sc, min(1, u * 2))
    if t < 0.08: cv = cv * 0.4 + 0.6
    return cv, dict(zoom=1.0 + 0.08 * ease_out(t / dur))

def screen_email(p, t, sw, sh):
    im = np.zeros((sh, sw, 3), np.float32) + np.array([0.035, 0.004, 0.01])
    im[:56] = np.array([0.11, 0.015, 0.025])
    for i in range(3): cv2.circle(im, (28 + i * 30, 28), 8, (0.55, 0.05, 0.08), -1)
    blend_s(im, text_mask("Neue Nachricht", 26, INTER), DIM * 1.6, sw / 2, 28)
    y = 110; cps = p.get("cps", 95); tt = t - 0.15
    for lab, val in p["fields"]:
        blend_s(im, text_mask(lab + ":", 34, INTER), DIM * 1.6, 34, y, "l")
        n = type_text_s(im, val, 36, 210, y, tt, cps)
        tt -= len(val) / cps + 0.08
        im[y + 28:y + 30, 30:sw - 30] = np.array([0.2, 0.02, 0.04]); y += 74
    y += 20
    # Fließtext mit Umbruch
    words = p["body"].split(); lines, cur = [], ""
    f = font(MONO, 40)
    for w_ in words:
        if f.getlength(cur + " " + w_) > sw - 80: lines.append(cur); cur = w_
        else: cur = (cur + " " + w_).strip()
    lines.append(cur)
    for l in lines:
        type_text_s(im, l, 40, 34, y, tt, cps * 1.4)
        tt -= len(l) / (cps * 1.4); y += 60
    return im

def screen_forum(p, t, sw, sh):
    im = np.zeros((sh, sw, 3), np.float32) + np.array([0.035, 0.004, 0.01])
    im[:56] = np.array([0.11, 0.015, 0.025])
    blend_s(im, text_mask("bitcointalk.org  ·  Beiträge von: satoshi", 24, INTER), DIM * 1.7, 30, 28, "l")
    n = int(p["count"] * ease_out(t / 1.6))
    blend_s(im, text_mask(f"{n}{'+' if n >= p['count'] else ''}", 46, MONO), HOT, sw - 30, 100, "r")
    blend_s(im, text_mask("Beiträge", 22, INTER), DIM * 1.6, sw - 30, 140, "r")
    rng = np.random.default_rng(2)
    scroll = t * 520
    for i in range(60):
        y = int(180 + i * 64 - scroll % 64 - (scroll // 64 % 1) * 0)
        yy_ = 180 + ((i * 64 - scroll) % (64 * 60))
        if yy_ > sh - 20 or yy_ < 170: continue
        y = int(yy_)
        wbar = int(rng.uniform(0.35, 0.8) * (sw - 260))
        im[y:y + 14, 34:34 + wbar] = np.array([0.45, 0.04, 0.07])
        im[y + 22:y + 30, 34:34 + int(wbar * 0.6)] = np.array([0.2, 0.02, 0.04])
        im[y:y + 14, sw - 170:sw - 40] = np.array([0.25, 0.02, 0.04])
    return im

def blend_s(im, mask, color, cx, cy, anchor="c"):
    h, w = mask.shape; sh, sw = im.shape[:2]
    x0 = int(cx - (w / 2 if anchor == "c" else (0 if anchor == "l" else w))); y0 = int(cy - h / 2)
    ax0, ay0, ax1, ay1 = max(0, x0), max(0, y0), min(sw, x0 + w), min(sh, y0 + h)
    if ax1 <= ax0 or ay1 <= ay0: return
    a = mask[ay0 - y0:ay1 - y0, ax0 - x0:ax1 - x0, None]
    im[ay0:ay1, ax0:ax1] = im[ay0:ay1, ax0:ax1] * (1 - a) + np.asarray(color, np.float32) * a

def type_text_s(im, text, size, x, cy, t, cps, color=HOT):
    n = int(max(0, t) * cps); shown = text[:n]
    if shown: blend_s(im, text_mask(shown, size, MONO), color, x, cy, "l")
    if 0 < t and (n < len(text) or int(t * 2.5) % 2 == 0) and t * cps < len(text) + cps * 0.8:
        cw = font(MONO, size).getlength(shown) if shown else 0
        im[int(cy - size * 0.5):int(cy + size * 0.5), int(x + cw + 3):int(x + cw + 3 + size * 0.55)] = color
    return n

def r_laptop(p, t, dur, rng):
    cv = BG_DARK.copy() * 0.8
    x0, y0, x1, y1 = SCR
    sw, sh = x1 - x0, y1 - y0
    scr = screen_email(p, t, sw, sh) if p["mode"] == "email" else screen_forum(p, t, sw, sh)
    # Bildschirm-Glow in den Raum
    g = cv2.GaussianBlur(cv2.resize(scr, (sw // 8, sh // 8)), (0, 0), 6)
    big = np.zeros((H, W, 3), np.float32); big[y0:y1, x0:x1] = cv2.resize(g, (sw, sh))
    cv += cv2.GaussianBlur(big, (0, 0), 60) * 2.2
    la = LAPTOP[..., 3:4]; cv = cv * (1 - la) + LAPTOP[..., :3] * la
    cv[y0:y1, x0:x1] = scr
    cv[y0:y1, x0:x1] += np.linspace(0.05, 0, sh, dtype=np.float32)[:, None, None]  # Spiegelung
    z = 1.0 + 0.55 * ease_io(t / dur)
    return cv, dict(zoom=z, cx=(x0 + x1) / 2, cy=y0 + sh * 0.42)

def r_paper(p, t, dur, rng):
    cv = BG_RED.copy()
    pl = cached("paper", lambda: photo_lum("raw/whitepaper.jpg", 560, 790))
    ph, pw = 790, 560; pl = pl[:ph, :pw]
    col = tint(np.clip(pl * 0.85 + 0.12, 0, 1))
    u = ease_out(t / 0.45)
    ang = -8 + 5 * u + 1.5 * math.sin(t); cx, cy = W * 0.32, H * 0.52 + 500 * (1 - u)
    M = cv2.getRotationMatrix2D((pw / 2, ph / 2), ang, 1.0); M[0, 2] += cx - pw / 2; M[1, 2] += cy - ph / 2
    img = cv2.warpAffine(col, M, (W, H)); a = cv2.warpAffine(np.ones((ph, pw), np.float32), M, (W, H))[..., None]
    sh = cv2.GaussianBlur(a, (0, 0), 22)[..., None] if a.ndim == 2 else cv2.GaussianBlur(a[..., 0], (0, 0), 22)[..., None]
    cv = cv * (1 - 0.55 * np.roll(np.roll(sh, 24, 0), 18, 1)) ; cv = cv * (1 - a) + img * a
    slam_text(cv, p["text"], 260, W * 0.92, H * 0.5, t - 0.25, INK, "r", maxw=W * 0.42)
    return cv, dict(zoom=1.0 + 0.06 * t / dur)

def r_hash(p, t, dur, rng):
    cv = np.zeros((H, W, 3), np.float32) + 0.012
    off = int(t * 160) % (HEX.shape[0] - H)
    tex = HEX[off:off + H]
    cv += tex[..., None] * np.array([0.30, 0.0, 0.04])
    # Leuchtband mit der echten Zeile
    by = int(H * 0.56)
    cv[by - 46:by + 46] = cv[by - 46:by + 46] * 0.25 + np.array([0.10, 0.0, 0.02])
    line = p["line"]; size = 36 if len(line) > 40 else 52
    x = W / 2 - font(MONO, size).getlength(line) / 2
    type_text(cv, line, size, x, by, t - 0.1, 110, HOT, MONO)
    s = slam_text(cv, p["text"], 260, W / 2, H * 0.30, t - 0.05, HOT, "c", glowc=HOT)
    return cv, dict(zoom=1.0 + 0.07 * t / dur)

GLYPHS = list("0123456789abcdef#$%&@*+=/\\<>")
def r_decode(p, t, dur, rng):
    cv = np.zeros((H, W, 3), np.float32) + 0.012
    off = int(t * 60) % (HEX.shape[0] - H)
    cv += HEX[off:off + H, :, None] * np.array([0.12, 0.0, 0.015])
    lines = p["lines"]; size = p.get("size", 130)
    while max(font(MONO, size).getlength(l) for l in lines) > W * 0.86: size -= 4
    lh = size * 1.5; y0 = H / 2 - lh * (len(lines) - 1) / 2; k = 0
    for li, l in enumerate(lines):
        x = W / 2 - font(MONO, size).getlength(l) / 2; cw = font(MONO, size).getlength("M")
        for ci, ch in enumerate(l):
            tl = 0.12 + k * 0.022; k += 1
            if ch == " ": continue
            if t < tl - 0.25: continue
            done = t >= tl
            c = ch if done else rng.choice(GLYPHS)
            col = HOT if done else DIM * 1.3
            blend(cv, text_mask(c, size, MONO), col, x + ci * cw + cw / 2, y0 + li * lh)
    return cv, dict(zoom=1.0 + 0.05 * t / dur)

def r_strike(p, t, dur, rng):
    cv = BG_DARK.copy()
    slam_text(cv, p["title"], 160, W / 2, H * 0.22, t, HOT, glowc=HOT)
    size = 96; f = font(MONO, size)
    for i, (old, new) in enumerate(p["pairs"]):
        y = H * 0.48 + i * 170; td = t - 0.1 - i * 0.2
        if td < 0: continue
        xo = W * 0.30 - f.getlength(old) / 2
        blend(cv, text_mask(old, size, MONO), DIM * 1.6, W * 0.30, y)
        u = ease_out((td - 0.15) / 0.25)
        if u > 0: cv[int(y - 4):int(y + 6), int(xo):int(xo + f.getlength(old) * u)] = HOT
        if td > 0.35:
            blend(cv, text_mask("→", size, INTER), DIM * 1.6, W * 0.52, y)
            type_text(cv, new, size, W * 0.60, y, td - 0.4, 34, HOT, MONO, caret=False)
    return cv, dict(zoom=1.0 + 0.05 * t / dur)

def r_transfer(p, t, dur, rng):
    cv = BG_DARK.copy()
    ax, bx, y = W * 0.2, W * 0.8, H * 0.52
    for x, lab in ((ax, p["a"]), (bx, p["b"])):
        m = text_mask(lab, 150); blend(cv, m, HOT, x, y)
    u = ease_io((t - 0.15) / 0.45)
    x_end = ax + 230 + (bx - ax - 460) * u
    for xs in range(int(ax + 230), int(x_end), 28): cv[int(y) - 3:int(y) + 3, xs:xs + 16] = DIM * 1.8
    v = ease_io((t - 0.4) / 0.9)
    if v > 0:
        cx = ax + 230 + (bx - ax - 460) * v
        coin = cv2.resize(BTC[..., 3], (120, 120)); l = cv2.resize(BTC_L, (120, 120))
        col = tint(np.clip(l + 0.15, 0, 1)); a = coin[..., None]
        y0, x0 = int(y - 60), int(cx - 60)
        cv += (radial(cx, y, 90) * 0.7)[..., None] * HOT
        cv[y0:y0 + 120, x0:x0 + 120] = cv[y0:y0 + 120, x0:x0 + 120] * (1 - a) + col * a
        blend(cv, text_mask(p["amount"], 84, MONO), HOT, cx, y - 130, 1, min(1, v * 4))
    if v >= 1:
        r = (t - 1.3) * 900
        if 0 < r < 400:
            ring = np.abs(np.sqrt((xx - bx) ** 2 + (yy - y) ** 2) - r) < 6
            cv[ring] = HOT * (1 - r / 400) + cv[ring] * (r / 400)
    blend(cv, text_mask(p["date"], 64, INTER), np.array([0.85, 0.25, 0.28]), W / 2, H * 0.80, 1, min(1, t * 3))
    blend(cv, text_mask("ERSTE TRANSAKTION", 110), HOT, W / 2, H * 0.22, 1, min(1, t * 4))
    return cv, dict(zoom=1.0 + 0.05 * t / dur)

def torii_layer():
    S = 2; im = Image.new("L", (900 * S, 760 * S), 0); d = ImageDraw.Draw(im)
    d.polygon([(0, 70 * S), (900 * S, 70 * S), (860 * S, 130 * S), (40 * S, 130 * S)], fill=255)   # Kasagi
    d.polygon([(0, 70 * S), (60 * S, 20 * S), (840 * S, 20 * S), (900 * S, 70 * S)], fill=255)
    d.rectangle((110 * S, 200 * S, 790 * S, 250 * S), fill=255)                                      # Nuki
    d.rectangle((420 * S, 130 * S, 480 * S, 200 * S), fill=255)
    d.polygon([(170 * S, 130 * S), (240 * S, 130 * S), (260 * S, 760 * S), (150 * S, 760 * S)], fill=255)
    d.polygon([(660 * S, 130 * S), (730 * S, 130 * S), (750 * S, 760 * S), (640 * S, 760 * S)], fill=255)
    return np.asarray(im.resize((900, 760), Image.LANCZOS)).astype(np.float32) / 255
TORII = torii_layer()

def r_torii(p, t, dur, rng):
    cv = BG_RED.copy() * (0.75 + 0.25 * (yy / H))[..., None]
    sun = radial(W * 0.5, H * 0.42, 1) * 0
    d = np.sqrt((xx - W * 0.5) ** 2 + (yy - H * 0.40) ** 2)
    cv += (np.clip((300 - d) / 4, 0, 1) * 0.55)[..., None] * np.array([1, 0.55, 0.5])
    sc = 0.9 + 0.25 * ease_io(t / dur)
    blend(cv, TORII, INK, W * 0.5, H * 0.68, sc * 0.82)
    cv[int(H * 0.93):] *= 0.3
    s = slam_text(cv, p["text"], 200, W / 2, H * 0.12, t - 0.1, INK)
    if p.get("sub"): blend(cv, text_mask(p["sub"], 54, INTER), INK, W / 2, H * 0.12 + 130, 1, min(1, max(0, t - 0.3) * 4))
    return cv, dict(zoom=1.0 + 0.05 * t / dur)

def r_place(p, t, dur, rng):
    pl = cached(("pl", p["img"]), lambda: photo_lum(f"places/{p['img']}.jpg", int(W * 1.2), int(H * 1.2)))
    z = 1 + 0.1 * ease_io(t / dur); ph, pw = pl.shape
    cw, ch = int(W * 1.18 / z), int(H * 1.18 / z)
    ox = int((pw - cw) * (0.2 + 0.6 * t / dur)); oy = (ph - ch) // 2
    crop = cv2.resize(pl[oy:oy + ch, ox:ox + cw], (W, H))
    cv = tint(np.clip(crop ** 1.1 * 0.62 + 0.03, 0, 1))
    if p.get("kanji"):
        km = text_mask(p["kanji"], 440, CJK)
        glow(cv, km, HOT, W * 0.72, H * 0.5, 1 + 0.05 * t, 0.8 * min(1, t * 3), 30); blend(cv, km, np.array([1.0, 0.55, 0.55]), W * 0.72, H * 0.5, 1 + 0.05 * t, 0.9 * min(1, t * 3))
    cv *= (0.35 + 0.65 * np.clip(np.abs(xx / W - 0.3) * 2.2, 0, 1))[..., None]
    slam_text(cv, p["text"], 300, W * 0.22, H * 0.5, t - 0.08, np.array([1.0, 0.85, 0.85]), "c", glowc=HOT)
    return cv, dict(zoom=1.0)

RENDER = dict(coin=r_coin, figure=r_figure, title=r_title, void=r_void, num=r_num, slam=r_slam, laptop=r_laptop,
              paper=r_paper, hash=r_hash, decode=r_decode, strike=r_strike, transfer=r_transfer, torii=r_torii, place=r_place)

# ---------------------------------------------------------------- Timeline
def wav_len(p):
    with wave.open(p) as w: return w.getnframes() / w.getframerate()

def build_timeline():
    words = json.load(open(A("voices/words_tight.json")))
    t = 0.35; shots, voices = [], []
    for i, seg in enumerate(SEGMENTS):
        vp = A("voices", f"seg_{i:02d}.wav"); L = wav_len(vp)
        voices.append((t, vp))
        for wi, kind, p in seg:
            st = t + words[i][wi][1] - 0.05 if wi > 0 else (t - GAP if i > 0 else 0.0)
            shots.append([max(0.0, st), kind, p])
        t += L + GAP
    total = t - GAP + OUTRO
    for k in range(len(shots)):
        shots[k].append((shots[k + 1][0] if k + 1 < len(shots) else total) - shots[k][0])
    return shots, voices, total

# ---------------------------------------------------------------- SFX
def sfx_track(shots, total):
    n = int((total + 1) * SR); out = np.zeros(n, np.float32); rng = np.random.default_rng(9)
    def add(t, sig, g):
        i = int(t * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * g
    def whoosh(d=0.35):
        m = int(d * SR); x = rng.normal(0, 1, m).astype(np.float32)
        env = np.sin(np.linspace(0, np.pi, m)) ** 2
        # einfache Tiefpass-Sweep über gleitenden Mittelwert
        k = np.linspace(40, 4, m).astype(int); cs = np.cumsum(x)
        y = np.array([(cs[i] - cs[max(0, i - k[i])]) / k[i] for i in range(m)], np.float32)
        return y * env
    def impact():
        m = int(0.7 * SR); tt = np.arange(m) / SR
        boom = np.sin(2 * np.pi * (55 - 25 * tt) * tt) * np.exp(-tt * 6)
        click = rng.normal(0, 1, m) * np.exp(-tt * 60)
        return (boom * 0.9 + click * 0.3).astype(np.float32)
    def tick():
        m = int(0.018 * SR); tt = np.arange(m) / SR
        return (rng.normal(0, 1, m) * np.exp(-tt * 400)).astype(np.float32)
    def zap():
        m = int(0.09 * SR); x = np.sign(np.sin(2 * np.pi * rng.uniform(200, 900) * np.arange(m) / SR))
        return (x * rng.normal(0.5, 0.3, m) * np.exp(-np.arange(m) / SR * 25)).astype(np.float32)
    W1 = whoosh()
    for st, kind, p, d in shots:
        add(max(0, st - 0.12), W1, 0.22)
        add(st, zap(), 0.07)
        if kind in ("slam", "title", "num", "coin"): add(st, impact(), 0.55 if kind == "slam" else 0.35)
        if kind in ("laptop", "hash", "decode"):
            for k in range(int(d * 22)): add(st + 0.15 + k / 22 + rng.uniform(0, 0.02), tick(), 0.10)
    return out

# ---------------------------------------------------------------- Hauptprogramm
def main():
    os.makedirs(A("build"), exist_ok=True)
    shots, voices, total = build_timeline()
    json.dump([(round(s, 3), k, round(d, 3)) for s, k, p, d in shots], open(A("build/timeline.json"), "w"), indent=0)
    print(f"Länge {total:.1f}s, {len(shots)} Shots")
    subprocess.run([sys.executable, A("music.py"), f"{total + 0.5:.2f}", A("build/music.wav")], check=True)
    vt = np.zeros(int((total + 1) * SR), np.float32)
    for st, vp in voices:
        with wave.open(vp) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        i = int(st * SR); vt[i:i + len(a)] += a[:len(vt) - i]
    def wr(path, x):
        x = np.clip(x, -1, 1)
        with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    wr(A("build/voice.wav"), vt / max(1e-6, abs(vt).max()) * 0.95)
    sf = sfx_track(shots, total); wr(A("build/sfx.wav"), sf / max(1e-6, abs(sf).max()) * 0.9)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "9M", "-bufsize", "18M",
                            "-pix_fmt", "yuv420p", A("build/video_noaudio.mp4")], stdin=subprocess.PIPE)
    nf = int(total * FPS); si = 0
    cut_times = [s[0] for s in shots]
    for fi in range(nf):
        t = fi / FPS
        while si + 1 < len(shots) and shots[si + 1][0] <= t: si += 1
        st, kind, p, d = shots[si]; lt = t - st
        rng = np.random.default_rng(fi)
        cv, cam = RENDER[kind](p, lt, d, rng)
        # Kamera: Zoom um Punkt + Shake nach Schnitt
        z = cam.get("zoom", 1.0); ccx, ccy = cam.get("cx", W / 2), cam.get("cy", H / 2)
        sh = 14 * math.exp(-lt * 9) * (1.6 if kind in ("slam", "num", "title") else 1.0)
        dx, dy = rng.normal(0, sh), rng.normal(0, sh)
        if abs(z - 1) > 0.002 or sh > 0.5:
            M = np.array([[z, 0, (1 - z) * ccx + dx], [0, z, (1 - z) * ccy + dy]], np.float32)
            cv = cv2.warpAffine(cv, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        # Glitch: erste 2 Frames nach Schnitt
        if lt < 2 / FPS:
            cv = cv.copy(); cv[..., 0] = np.roll(cv[..., 0], 16, 1); cv[..., 2] = np.roll(cv[..., 2], -16, 1)
            for _ in range(7):
                y0 = int(rng.integers(0, H - 80)); hh = int(rng.integers(8, 80))
                cv[y0:y0 + hh] = np.roll(cv[y0:y0 + hh], int(rng.integers(-120, 120)), 1)
            cv *= 1.12
        cv = cv * VIGNETTE * SCAN + GRAIN[fi % 8]
        if t > total - 0.5: cv *= max(0, (total - t) / 0.5)
        enc.stdin.write((np.clip(cv, 0, 1) * 255).astype(np.uint8).tobytes())
        if fi % 150 == 0: print(f"frame {fi}/{nf}", flush=True)
    enc.stdin.close(); enc.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", A("build/video_noaudio.mp4"), "-i", A("build/music.wav"),
                    "-i", A("build/voice.wav"), "-i", A("build/sfx.wav"), "-filter_complex",
                    "[2:a]aformat=channel_layouts=stereo,asplit=2[v][sc];"
                    "[1:a]volume=0.7[m];[m][sc]sidechaincompress=threshold=0.04:ratio=5:attack=10:release=250[md];"
                    "[3:a]aformat=channel_layouts=stereo,volume=0.45[fx];"
                    "[md][v][fx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.0:LRA=9[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    A("build/satoshi_video.mp4")], check=True)
    print("fertig:", A("build/satoshi_video.mp4"))

if __name__ == "__main__":
    main()
