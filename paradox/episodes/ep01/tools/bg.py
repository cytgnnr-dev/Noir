"""Procedural backgrounds for EP01, drawn in the poster's flat/outlined style.
All functions return RGB PIL images at 1080x1920 (drawn at 2x and downsampled)."""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
S = 2  # supersample
OUT = (27, 21, 20)
FONT_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"


def font(sz):
    return ImageFont.truetype(FONT_B, sz)


def canvas(col=(0, 0, 0)):
    im = Image.new("RGB", (W * S, H * S), col)
    return im, ImageDraw.Draw(im)


def done(im):
    return im.resize((W, H), Image.LANCZOS)


def P(pts):
    return [(x * S, y * S) for x, y in pts]


def poly(d, pts, fill, w=4, outline=OUT):
    d.polygon(P(pts), fill=fill)
    if w:
        pp = P(pts) + [P(pts)[0]]
        d.line(pp, fill=outline, width=w * S, joint="curve")


def rect(d, x0, y0, x1, y1, fill, w=4, outline=OUT):
    poly(d, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, w, outline)


def ell(d, cx, cy, rx, ry, fill, w=4, outline=OUT):
    d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=fill,
              outline=outline if w else None, width=w * S)


def vgrad(im, top, bot, y0=0, y1=H):
    d = ImageDraw.Draw(im)
    for y in range(y0 * S, y1 * S):
        t = (y - y0 * S) / max(1, (y1 - y0) * S)
        c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W * S, y)], fill=c)


def glow(im, cx, cy, r, col, strength=0.55):
    g = Image.new("RGB", im.size, (0, 0, 0))
    gd = ImageDraw.Draw(g)
    gd.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=col)
    g = g.filter(ImageFilter.GaussianBlur(r * S * 0.45))
    return Image.blend(im, Image.composite(g, im, g.convert("L")), 0) if False else \
        Image.fromarray(__import__("numpy").clip(__import__("numpy").array(im, dtype=float) +
                        __import__("numpy").array(g, dtype=float) * strength, 0, 255).astype("uint8"))


# ---------------------------------------------------------------- sky + Watcher
def watcher(d, cx, cy, r, lid=0.0):
    """Giant cracked eye-moon. lid: 0 open .. 1 closed."""
    ell(d, cx, cy, r, r, (217, 210, 195), 5)
    # shadow crescent
    m = Image.new("L", (W * S, H * S), 0); md = ImageDraw.Draw(m)
    md.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=255)
    md.ellipse([(cx - r * 1.12) * S, (cy - r * 1.05) * S, (cx + r * 0.78) * S, (cy + r * 0.92) * S], fill=0)
    d._image.paste((178, 170, 156), (0, 0, W * S, H * S), m) if hasattr(d, "_image") else None
    ell(d, cx, cy, r, r, None, 5)
    rnd = random.Random(7)
    for _ in range(7):  # cracks
        a = rnd.uniform(0, 6.28); x, y = cx + math.cos(a) * r * 0.95, cy + math.sin(a) * r * 0.95
        pts = [(x, y)]
        for _ in range(4):
            a += rnd.uniform(-0.6, 0.6); x -= math.cos(a) * r * 0.12; y -= math.sin(a) * r * 0.12
            pts.append((x, y))
        d.line(P(pts), fill=(120, 112, 100), width=2 * S)
    ell(d, cx, cy + r * 0.05, r * 0.38, r * 0.38, (58, 56, 62), 4)
    ell(d, cx, cy + r * 0.05, r * 0.24, r * 0.24, (10, 10, 12), 0)
    ell(d, cx + r * 0.1, cy - r * 0.07, r * 0.06, r * 0.06, (235, 232, 225), 0)
    if lid > 0:
        # upper lid comes down: fill circle region above a moving line with lid colour
        ly = cy - r + 2 * r * lid
        mask = Image.new("L", d.im.size if hasattr(d.im, "size") else (W * S, H * S), 0)
        md = ImageDraw.Draw(mask)
        md.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=255)
        md.rectangle([0, int(ly * S), W * S, H * S], fill=0)
        return mask, ly
    return None, None


def sky(watcher_xy=(540, 640), watcher_r=300, lid=0.0, houses=True, seed=3):
    im, d = canvas()
    vgrad(im, (18, 22, 40), (52, 44, 74))
    d = ImageDraw.Draw(im)
    rnd = random.Random(seed)
    for _ in range(140):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H * 0.7)
        ell(d, x, y, 1.6, 1.6, (200, 200, 220), 0)
    # clouds
    for _ in range(9):
        cx, cy = rnd.uniform(-100, W + 100), rnd.uniform(200, 1300)
        for k in range(6):
            ell(d, cx + rnd.uniform(-160, 160), cy + rnd.uniform(-40, 40), rnd.uniform(80, 170), rnd.uniform(40, 80),
                (62, 52, 86) if k % 2 else (74, 62, 100), 0)
    # green glow on horizon (the Fold)
    im = glow(im, 200, 1500, 420, (60, 140, 50), 0.5)
    d = ImageDraw.Draw(im)
    cx, cy = watcher_xy
    m, ly = watcher(d, cx, cy, watcher_r, 0)
    if lid > 0:
        mask = Image.new("L", im.size, 0); md = ImageDraw.Draw(mask)
        md.ellipse([(cx - watcher_r) * S, (cy - watcher_r) * S, (cx + watcher_r) * S, (cy + watcher_r) * S], fill=255)
        ly = cy - watcher_r + 2 * watcher_r * lid
        md.rectangle([0, int(ly * S), W * S, H * S], fill=0)
        lidim = Image.new("RGB", im.size, (196, 186, 170))
        im.paste(lidim, (0, 0), mask)
        d = ImageDraw.Draw(im)
        if lid < 1:
            hw = math.sqrt(max(0, watcher_r ** 2 - (ly - cy) ** 2))
            d.line(P([(cx - hw, ly), (cx + hw, ly)]), fill=OUT, width=6 * S)
        else:
            d.line(P([(cx - watcher_r, cy), (cx + watcher_r, cy)]), fill=OUT, width=6 * S)
        ell(d, cx, cy, watcher_r, watcher_r, None, 5)
    if houses:
        base = 1560
        xs = [-40, 230, 520, 760]
        for i, x in enumerate(xs):
            w = 300; hgt = 260 + (i % 2) * 90
            poly(d, [(x, base), (x, base - hgt), (x + w / 2, base - hgt - 150), (x + w, base - hgt), (x + w, base)], (22, 25, 40), 4)
            for wy in range(2):
                for wx in range(2):
                    lit = rnd.random() < 0.5
                    rect(d, x + 50 + wx * 120, base - hgt + 40 + wy * 110, x + 120 + wx * 120, base - hgt + 120 + wy * 110,
                         (242, 180, 90) if lit else (40, 44, 64), 3)
        rect(d, -10, base, W + 10, H + 10, (16, 18, 28), 0)
        # power pole + lines
        poly(d, [(930, 1580), (930, 700), (946, 700), (946, 1580)], (30, 26, 30), 3)
        rect(d, 870, 740, 1010, 756, (30, 26, 30), 3)
        d.line(P([(-10, 830), (500, 900), (938, 748)]), fill=OUT, width=3 * S)
        d.line(P([(-10, 880), (480, 960), (938, 752)]), fill=OUT, width=3 * S)
    return done(im)


# ---------------------------------------------------------------- gas station exterior
def gas_ext(sign_on=True):
    im = sky(watcher_xy=(330, 300), watcher_r=150, houses=False)
    im = im.resize((W * S, H * S))
    d = ImageDraw.Draw(im)
    rect(d, -10, 1250, W + 10, H + 10, (42, 42, 52), 0)  # asphalt
    for x in range(-100, W, 220):
        rect(d, x, 1700, x + 120, 1716, (200, 190, 120), 0)
    # store building
    rect(d, 60, 860, 1020, 1300, (58, 63, 82), 5)
    rect(d, 120, 960, 640, 1240, (207, 232, 228), 5)  # big window, lit
    for x in (250, 380, 510):
        d.line(P([(x, 960), (x, 1240)]), fill=OUT, width=4 * S)
    rect(d, 720, 980, 900, 1300, (180, 210, 206), 5)  # door
    d.line(P([(810, 980), (810, 1300)]), fill=OUT, width=4 * S)
    rect(d, 60, 820, 1020, 870, (90, 96, 120), 5)
    # shelves seen through window
    rnd = random.Random(2)
    for row in range(3):
        y = 1010 + row * 70
        for x in range(130, 630, 34):
            if rnd.random() < 0.8:
                c = rnd.choice([(242, 180, 90), (184, 102, 214), (115, 201, 89), (255, 122, 46), (90, 140, 200)])
                rect(d, x, y, x + 26, y + 44, c, 2)
    # canopy
    rect(d, -20, 560, W + 20, 680, (217, 210, 195), 6)
    rect(d, -20, 640, W + 20, 680, (255, 122, 46), 0)
    d.line(P([(-20, 680), (W + 20, 680)]), fill=OUT, width=6 * S)
    for x in (220, 860):
        rect(d, x, 680, x + 40, 1400, (150, 146, 140), 4)
    for x in (150, 450, 750):
        ell(d, x + 90, 700, 70, 14, (255, 245, 210), 3)
    im = glow(im, 540, 900, 520, (90, 110, 100), 0.35)
    d = ImageDraw.Draw(im)
    # sign pole + sign
    rect(d, 1010, 180, 1030, 1300, (40, 36, 40), 3)
    rect(d, 700, 120, 1060, 380, (30, 32, 44), 6)
    on = (115, 201, 89); off = (50, 70, 50)
    f = font(60)
    for i, (txt, y) in enumerate([("GAS-N-", 140), ("GO-", 210), ("AWAY", 280)]):
        col = on if (sign_on or i != 1) else off
        tw = d.textlength(txt, font=font(60 * S))
        d.text((880 * S - tw / 2, y * S), txt, font=font(60 * S), fill=col, stroke_width=3 * S, stroke_fill=OUT)
    return done(im)


def gas_ext_fg():
    """Foreground pump island (RGBA) hiding lower legs."""
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    poly(d, [(-20, 1560), (W + 20, 1560), (W + 20, 1720), (-20, 1720)], (150, 146, 140), 6)
    poly(d, [(-20, 1720), (W + 20, 1720), (W + 20, 1760), (-20, 1760)], (110, 106, 100), 6)
    for x in (130, 620):
        rect(d, x, 1180, x + 260, 1560, (184, 60, 50), 6)
        rect(d, x + 40, 1230, x + 220, 1330, (20, 30, 30), 4)
        d.text(((x + 60) * S, 1250 * S), "3.99", font=font(54 * S), fill=(115, 201, 89))
        rect(d, x + 30, 1400, x + 230, 1440, (120, 40, 34), 3)
    return im.resize((W, H), Image.LANCZOS)


# ---------------------------------------------------------------- interior, counter side (Del)
SLUSH = {"red": (214, 58, 64), "blue": (60, 120, 220), "green": (115, 201, 89)}


def slushie(d, x, y, sc, col):
    c = SLUSH[col]
    dark = tuple(int(v * 0.7) for v in c)
    rect(d, x, y, x + 300 * sc, y + 520 * sc, (190, 196, 204), 5)
    for k in range(2):
        tx = x + (20 + k * 145) * sc
        rect(d, tx, y + 30 * sc, tx + 120 * sc, y + 300 * sc, (230, 240, 245), 4)
        rect(d, tx + 6 * sc, y + 110 * sc, tx + 114 * sc, y + 294 * sc, c, 0)
        d.arc([(tx + 20 * sc) * S, (y + 140 * sc) * S, (tx + 100 * sc) * S, (y + 240 * sc) * S], 200, 340, fill=dark, width=6 * S)
        rect(d, tx, y + 30 * sc, tx + 120 * sc, y + 300 * sc, None, 4)
        rect(d, tx + 40 * sc, y + 320 * sc, tx + 80 * sc, y + 380 * sc, (60, 60, 70), 3)
    rect(d, x, y + 440 * sc, x + 300 * sc, y + 520 * sc, (90, 96, 110), 5)


def interior(slush="blue", blur=0):
    im, d = canvas((0, 0, 0))
    vgrad(im, (150, 178, 172), (110, 136, 132))
    d = ImageDraw.Draw(im)
    rect(d, -10, -10, W + 10, 120, (60, 66, 80), 5)  # ceiling
    for x in (120, 620):
        rect(d, x, 110, x + 340, 150, (240, 255, 252), 4)
    im = glow(im, 540, 140, 520, (120, 160, 150), 0.5)
    d = ImageDraw.Draw(im)
    # shelves
    rnd = random.Random(5)
    for row in range(5):
        y = 300 + row * 190
        rect(d, 330, y + 150, 1090, y + 170, (110, 80, 60), 4)
        x = 340
        while x < 1060:
            w = rnd.choice([40, 50, 60, 70]); h = rnd.choice([90, 110, 130])
            c = rnd.choice([(242, 180, 90), (184, 102, 214), (115, 201, 89), (255, 122, 46), (90, 140, 200),
                            (214, 58, 64), (230, 220, 200)])
            rect(d, x, y + 150 - h, x + w, y + 150, c, 3)
            if rnd.random() < 0.5:
                rect(d, x + 6, y + 150 - h + 20, x + w - 6, y + 150 - h + 40, (245, 240, 230), 0)
            x += w + 6
    # cardboard sign
    poly(d, [(40, 230), (300, 210), (310, 400), (50, 410)], (196, 160, 110), 4)
    d.text((70 * S, 250 * S), "CURIOSITIES", font=font(30 * S), fill=(60, 30, 30))
    d.text((110 * S, 310 * S), "— ASK —", font=font(34 * S), fill=(160, 40, 40))
    slushie(d, 20, 560, 1.0, slush)
    # floor strip behind counter
    rect(d, -10, 1250, W + 10, H + 10, (80, 86, 96), 0)
    out = done(im)
    if blur:
        out = out.filter(ImageFilter.GaussianBlur(blur))
    return out


def counter_fg(with_jar=False, jar_y=0.0):
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if with_jar:
        jar(d, 640, 1270 + 200 * (1 - jar_y), 0.55)
    poly(d, [(-20, 1240), (W + 20, 1240), (W + 20, 1310), (-20, 1310)], (120, 84, 56), 5)
    poly(d, [(-20, 1310), (W + 20, 1310), (W + 20, H + 20), (-20, H + 20)], (66, 52, 48), 5)
    for x in range(60, W, 240):
        rect(d, x, 1380, x + 180, 1800, (78, 62, 56), 4)
    # register
    rect(d, 820, 1060, 1060, 1240, (60, 64, 76), 5)
    rect(d, 850, 1080, 1030, 1150, (115, 201, 89), 4)
    d.text((870 * S, 1090 * S), "0.00", font=font(46 * S), fill=(20, 40, 20))
    return im.resize((W, H), Image.LANCZOS)


def jar(d, cx, bottom, sc, glow_col=(184, 102, 214)):
    w, h = 300 * sc, 380 * sc
    rect(d, cx - w / 2, bottom - h, cx + w / 2, bottom, (200, 225, 235), 5)
    rect(d, cx - w / 2 + 12 * sc, bottom - h * 0.8, cx + w / 2 - 12 * sc, bottom - 10 * sc, glow_col, 0)
    for k in range(5):
        yy = bottom - h * 0.75 + k * h * 0.13
        d.arc([(cx - w * 0.35) * S, yy * S, (cx + w * 0.35) * S, (yy + 40 * sc) * S], 0, 180, fill=(240, 200, 250), width=int(5 * S * sc))
    rect(d, cx - w / 2, bottom - h, cx + w / 2, bottom, None, 5)
    rect(d, cx - w / 2 - 10 * sc, bottom - h - 50 * sc, cx + w / 2 + 10 * sc, bottom - h, (184, 60, 50), 5)
    rect(d, cx - w * 0.38, bottom - h * 0.55, cx + w * 0.38, bottom - h * 0.3, (245, 238, 220), 4)
    f = font(int(52 * sc * S))
    tw = d.textlength("TUESDAY", font=f)
    d.text((cx * S - tw / 2, (bottom - h * 0.52) * S), "TUESDAY", font=f, fill=(40, 20, 30))


def jar_insert(open_amt=0.0):
    im = interior("blue", blur=0).filter(ImageFilter.GaussianBlur(10))
    im = im.resize((W * S, H * S))
    d = ImageDraw.Draw(im)
    poly(d, [(-20, 1300), (W + 20, 1300), (W + 20, H + 20), (-20, H + 20)], (120, 84, 56), 6)
    im = glow(im, 540, 1000, 500, (120, 60, 150), 0.6)
    d = ImageDraw.Draw(im)
    jar(d, 540, 1480, 1.6)
    return done(im)


def slush_insert(col):
    im, d = canvas()
    vgrad(im, (150, 178, 172), (110, 136, 132))
    d = ImageDraw.Draw(im)
    slushie(d, 120, 260, 2.8, col)
    return done(im)


# ---------------------------------------------------------------- interior reverse (Otis side): door + windows
def reverse(blur=0):
    im, d = canvas()
    vgrad(im, (140, 168, 162), (104, 128, 124))
    d = ImageDraw.Draw(im)
    rect(d, -10, -10, W + 10, 120, (60, 66, 80), 5)
    rect(d, 260, 110, 820, 150, (240, 255, 252), 4)
    # windows to the night
    rect(d, 40, 300, 1040, 1300, (24, 28, 48), 6)
    for x in (290, 540, 790):
        d.line(P([(x, 300), (x, 1300)]), fill=OUT, width=5 * S)
    rnd = random.Random(9)
    for _ in range(60):
        ell(d, rnd.uniform(50, 1030), rnd.uniform(310, 700), 1.6, 1.6, (200, 200, 220), 0)
    rect(d, 40, 980, 1040, 1300, (42, 42, 52), 0)  # asphalt outside
    for x in (150, 650):
        rect(d, x, 900, x + 120, 1100, (184, 60, 50), 4)  # pumps outside
    rect(d, -10, 820, W + 10, 860, (217, 210, 195), 4)  # canopy edge outside
    rect(d, 40, 300, 1040, 1300, None, 6)
    # flyer
    poly(d, [(820, 360), (1000, 350), (1010, 590), (830, 600)], (240, 236, 220), 4)
    d.text((850 * S, 380 * S), "LOST:", font=font(40 * S), fill=(40, 30, 30))
    d.text((850 * S, 440 * S), "DOG?", font=font(54 * S), fill=(160, 40, 40))
    ell(d, 915, 545, 40, 26, (90, 70, 60), 3)
    rect(d, -10, 1300, W + 10, H + 10, (92, 98, 110), 0)
    im = glow(im, 540, 150, 520, (120, 160, 150), 0.4)
    out = done(im)
    if blur:
        out = out.filter(ImageFilter.GaussianBlur(blur))
    return out


def counter_strip(top=1850):
    """Close-up counter edge for MCU shots of Del (RGBA)."""
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    poly(d, [(-20, top), (W + 20, top), (W + 20, top + 50), (-20, top + 50)], (120, 84, 56), 5)
    poly(d, [(-20, top + 50), (W + 20, top + 50), (W + 20, H + 20), (-20, H + 20)], (66, 52, 48), 5)
    return im.resize((W, H), Image.LANCZOS)
