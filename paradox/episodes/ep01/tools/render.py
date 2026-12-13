"""Render EP01 to frames + MP4 (clean) + MP4 (guide with subtitles) + SRT + cue sheet.
usage: python3 render.py [--preview N]   (N = render only every Nth frame, for checks)"""
import os, sys, math, random, json, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(__file__))
import bg, chars, episode

FPS = 24
W, H = 1080, 1920
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BUILD = os.path.join(ROOT, "build")
POSTER = os.path.join(ROOT, "..", "..", "reference", "style-reference-poster.png")
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"


# ------------------------------------------------------------------ timing
def shot_dur(s):
    if "dur" in s:
        return s["dur"]
    words = len(s["line"][1].split())
    return max(1.3, 0.36 * words + 0.9) + s.get("hold", 0)


def timeline():
    t, out = 0.0, []
    for i, s in enumerate(episode.SHOTS):
        d = shot_dur(s)
        out.append(dict(i=i, start=t, dur=d, shot=s))
        t += d
    return out, t


def at(fx, name):
    for f in fx:
        if f.startswith(name + "@"):
            return float(f.split("@")[1])
        if f == name:
            return 0.0
    return None


def ease(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


# ------------------------------------------------------------------ static assets
_cache = {}


def get_bg(key):
    if key in _cache:
        return _cache[key]
    if key == "sky":
        im = bg.sky()
    elif key.startswith("sky_lid"):
        im = bg.sky(lid=float(key.split(":")[1]))
    elif key == "gas_ext":
        im = bg.gas_ext(True)
    elif key == "gas_ext_off":
        im = bg.gas_ext(False)
    elif key == "gas_ext_fg":
        im = bg.gas_ext_fg()
    elif key == "interior":
        im = bg.interior("blue")
    elif key == "interior_blur":
        im = bg.interior("blue", blur=9)
    elif key == "reverse_blur":
        im = bg.reverse(blur=9)
    elif key == "counter_fg":
        im = bg.counter_fg()
    elif key.startswith("counter_jar"):
        im = bg.counter_fg(True, float(key.split(":")[1]))
    elif key == "counter_mcu":
        im = bg.counter_strip()
    elif key == "jar_insert":
        im = bg.jar_insert()
    elif key.startswith("slush_"):
        im = bg.slush_insert(key.split("_")[1])
    elif key in ("title", "endcard"):
        im = title_card(key == "endcard")
    else:
        raise KeyError(key)
    _cache[key] = im
    return im


def title_card(end=False):
    base = bg.sky(watcher_xy=(540, 290), watcher_r=170, houses=True).filter(ImageFilter.GaussianBlur(6 if end else 3))
    p = Image.open(POSTER).convert("RGB")
    t = p.crop((0, 0, 720, 360))  # the poster's own logo
    t = t.resize((1000, 500), Image.LANCZOS)
    m = Image.new("L", t.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([30, 30, 970, 470], 60, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(28))
    base.paste(t, (40, 520 if not end else 600), m)
    d = ImageDraw.Draw(base)
    f1 = ImageFont.truetype(FONT, 46)
    f2 = ImageFont.truetype(FONT, 62)
    if not end:
        lines = [("EPISODE 1", f1, (200, 200, 220)), (f'"{episode.TITLE.upper()}"', f2, (115, 201, 89))]
        y = 1080
    else:
        lines = [("SOMEWHERE BETWEEN", f1, (200, 200, 220)), ("REALITY AND CHAOS.", f1, (200, 200, 220)),
                 ("EPISODE 2 SOON", f2, (115, 201, 89))]
        y = 1160
    for txt, f, col in lines:
        tw = d.textlength(txt, font=f)
        d.text(((W - tw) / 2, y), txt, font=f, fill=col, stroke_width=4, stroke_fill=(10, 10, 16))
        y += f.size + 30
    return base


# grain + vignette
_rng = np.random.default_rng(1)
GRAIN = (_rng.normal(0, 6, (H + 64, W + 64, 1))).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W]
VIG = (1 - 0.32 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * 0.45) / (H / 2)) ** 2) ** 1.4).clip(0.55, 1)[..., None].astype(np.float32)

CAST = None


def place(frame, im, x, y, s, flip=False, alpha=1.0, sy=1.0):
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    w, h = int(im.width * s), int(im.height * s * sy)
    im = im.resize((w, h), Image.BILINEAR)
    if alpha < 1:
        a = im.split()[3].point(lambda v: int(v * alpha))
        im.putalpha(a)
    frame.paste(im, (int(x - w / 2), int(y - h)), im)


def render_frame(args):
    fi, gt, sh, out_path = args
    global CAST
    if CAST is None:
        CAST = chars.Cast()
    s = sh["shot"]; t = gt - sh["start"]; d = sh["dur"]; fx = s.get("fx", [])
    rnd = random.Random(sh["i"] * 1000 + 17)

    # background
    key = s["bg"]
    tb = at(fx, "watcher_blink")
    if key == "sky" and tb is not None and 0 <= t - tb < 0.5:
        lid = round(math.sin(math.pi * (t - tb) / 0.5) * 10) / 10
        if lid > 0:
            key = "sky_lid:%.1f" % lid
    if key == "gas_ext" and "sign_flicker" in fx:
        ph = int(gt * 12)
        if random.Random(ph).random() < 0.18:
            key = "gas_ext_off"
    frame = get_bg(key).convert("RGBA").copy()

    fgkey = s.get("fg")
    if fgkey == "counter_jar":
        tj = (t - 0.5) / 0.8
        fgkey = "counter_jar:%.2f" % (round(ease(tj) * 12) / 12) if tj > 0 else "counter_fg"
    talker = s["line"][0] if s.get("line") and not s.get("offscreen") else None

    def draw_layers(front):
        for li, L in enumerate(s.get("layers", [])):
            if bool(L.get("front")) != front:
                continue
            k = L["k"]; x, y, sc = L["x"], L["y"], L["s"]
            is_head = k in ("neutral", "annoyed", "laugh", "terrified", "smug")
            # blink
            blink = False
            if is_head:
                br = random.Random(sh["i"] * 31 + li)
                tt = br.uniform(0.6, 1.6)
                while tt < d:
                    if 0 <= t - tt < 0.13:
                        blink = True
                    tt += br.uniform(2.2, 4.2)
            im = CAST.get(L["c"], k, blink)
            # idle breathing
            sy = 1 + 0.005 * math.sin(2 * math.pi * 0.3 * gt + li)
            # talking: head bob
            if talker == L["c"]:
                env = min(1, t / 0.15) * min(1, max(0, (d - s.get("hold", 0) - 0.2 - t) / 0.2))
                amp = 9 if is_head else 4
                y -= env * amp * abs(math.sin(2 * math.pi * 2.3 * t)) + env * 3 * math.sin(2 * math.pi * 5.1 * t)
                x += env * 3 * math.sin(2 * math.pi * 1.1 * t)
            alpha = 1.0
            if "run" in L:
                x0, x1, t0, t1 = L["run"]
                p = ease((t - t0) / (t1 - t0))
                x = x0 + (x1 - x0) * p
                if 0 < p < 1:
                    y -= abs(math.sin(2 * math.pi * 2.6 * t)) * 22
                if t > t1:
                    alpha = max(0, 1 - (t - t1) / 0.25)
                if alpha <= 0:
                    continue
            place(frame, im, x, y, sc, L.get("flip", False), alpha, sy)

    draw_layers(False)
    if fgkey:
        fgim = get_bg(fgkey)
        frame.alpha_composite(fgim)
    draw_layers(True)

    # caption
    for f in fx:
        if f.startswith("caption:"):
            txt = f.split(":", 1)[1]
            a = min(1, t / 0.5) * min(1, max(0, (d - 0.6 - t) / 0.5))
            if a > 0:
                ov = Image.new("RGBA", frame.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
                fnt = ImageFont.truetype(FONT, 44); tw = od.textlength(txt, font=fnt)
                od.text(((W - tw) / 2, 1700), txt, font=fnt, fill=(235, 235, 240, int(255 * a)),
                        stroke_width=4, stroke_fill=(10, 10, 16, int(255 * a)))
                frame.alpha_composite(ov)

    img = frame.convert("RGB")
    # camera
    z0, z1 = s.get("cam", (1.0, 1.0))
    z = z0 + (z1 - z0) * ease(t / d)
    ox = oy = 0.0
    if "shake" in fx and t < 0.45:
        k = (0.45 - t) / 0.45
        ox, oy = rnd.uniform(-1, 1) * 0 + 18 * k * math.sin(t * 90), 14 * k * math.cos(t * 77)
    if z != 1.0 or ox or oy:
        cw, ch = W / z, H / z
        cx, cy = W / 2 + ox, H * 0.46 + oy
        x0 = min(max(0, cx - cw / 2), W - cw); y0 = min(max(0, cy - ch * 0.46), H - ch)
        img = img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    arr = np.asarray(img).astype(np.float32)
    # glitch
    tg = at(fx, "glitch")
    if tg is not None and 0 <= t - tg < 0.4:
        g = random.Random(fi)
        sh_px = g.randint(8, 30)
        arr[..., 0] = np.roll(arr[..., 0], sh_px, axis=1)
        arr[..., 2] = np.roll(arr[..., 2], -sh_px, axis=1)
        for _ in range(7):
            y0 = g.randint(0, H - 80); hh = g.randint(10, 80)
            arr[y0:y0 + hh] = np.roll(arr[y0:y0 + hh], g.randint(-90, 90), axis=1)
        for _ in range(3):  # Fold crease lines
            y0 = g.randint(0, H - 6)
            arr[y0:y0 + 5] = [184, 242, 92]
    # flash
    tf = at(fx, "flash")
    if tf is not None and t >= tf:
        a = max(0, 1 - (t - tf) / 0.6)
        arr = arr * (1 - a) + 255 * a
    # fades between scenes (title/end)
    if s["bg"] in ("title", "endcard"):
        a = min(1, t / 0.4) * min(1, (d - t) / 0.4)
        arr = arr * a
    # vignette + grain
    gx, gy = 0, 0  # static grain: per-frame noise makes files huge
    arr = arr * VIG + GRAIN[gy:gy + H, gx:gx + W]
    Image.fromarray(arr.clip(0, 255).astype(np.uint8)).save(out_path, quality=92)


# ------------------------------------------------------------------ subtitles / cues
def ts(t, srt=True):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",") if srt else f"{h:d}:{m:02d}:{s:05.2f}"


def write_text_files(tl, total):
    names = {"otis": "OTIS", "del": "DEL"}
    srt, ass_ev, script = [], [], []
    n = 1
    for sh in tl:
        s = sh["shot"]
        if not s.get("line"):
            continue
        sp, txt = s["line"]
        a = sh["start"] + 0.1
        b = sh["start"] + sh["dur"] - s.get("hold", 0) - 0.05
        srt.append(f"{n}\n{ts(a)} --> {ts(b)}\n{txt}\n"); n += 1
        col = "&H0059C973" if sp == "otis" else "&H00D666B8"
        ass_ev.append(f"Dialogue: 0,{ts(a, False)},{ts(b, False)},Sub,,0,0,0,,{{\\c{col}}}{names[sp]}:{{\\c&H00FFFFFF}} {txt}")
        script.append(f"| {ts(a, False)} – {ts(b, False)} | {names[sp]} | {txt} |")
    open(os.path.join(ROOT, "ep01_dialogue.srt"), "w").write("\n".join(srt))
    ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter,52,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,5,0,8,80,80,330,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ass_ev) + "\n"
    open(os.path.join(BUILD, "guide.ass"), "w").write(ass)
    cues = []
    for sh in tl:
        for f in sh["shot"].get("fx", []):
            name = f.split("@")[0].split(":")[0]
            off = at([f], name) if "@" in f else 0.0
            label = {"watcher_blink": "SFX: giant eye blink (deep wet whoosh)", "chime": "SFX: shop door chime",
                     "shake": "SFX: impact / sting", "glitch": "SFX: reality glitch", "flash": "SFX: magic jar opening (whoomp)",
                     "sign_flicker": "SFX: neon buzz (loop)", "caption": "MUSIC: start night ambience"}.get(name)
            if label:
                cues.append(f"| {ts(sh['start'] + off, False)} | {label} |")
    md = f"""# EP01 — "{episode.TITLE}" — Dialogue & cue sheet

Length: {ts(total, False)} · 1080×1920 · {FPS} fps. Times = when the line should be spoken (also in `ep01_dialogue.srt`).
The character who speaks bobs their head during their line, so you can match the voice in CapCut.

## Dialogue
| Time | Who | Line |
|---|---|---|
""" + "\n".join(script) + """

## Sound cues (suggestions)
| Time | Cue |
|---|---|
""" + "\n".join(cues) + "\n| end | MUSIC: sting on the end card |\n"
    open(os.path.join(ROOT, "ep01_script_and_cues.md"), "w").write(md)


def main():
    step = 1
    if "--preview" in sys.argv:
        step = int(sys.argv[sys.argv.index("--preview") + 1])
    tl, total = timeline()
    print("total %.1fs, %d shots" % (total, len(tl)))
    fdir = os.path.join(BUILD, "frames")
    os.makedirs(fdir, exist_ok=True)
    for f in os.listdir(fdir):
        os.remove(os.path.join(fdir, f))
    jobs = []
    nframes = int(round(total * FPS))
    k = 0
    for fi in range(0, nframes, step):
        gt = fi / FPS
        sh = next(x for x in tl if x["start"] <= gt < x["start"] + x["dur"] + 1e-9) if gt < total else tl[-1]
        jobs.append((fi, gt, sh, os.path.join(fdir, "%05d.jpg" % k))); k += 1
    with Pool(4) as p:
        for n, _ in enumerate(p.imap(render_frame, jobs, chunksize=8)):
            if n % 240 == 0:
                print("frame", n, "/", len(jobs), flush=True)
    write_text_files(tl, total)
    if step == 1:
        clean = os.path.join(ROOT, "ep01_clean.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "%05d.jpg"),
                        "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-tune", "animation", "-pix_fmt", "yuv420p", "-movflags", "+faststart", clean], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", clean, "-vf", "ass=" + os.path.join(BUILD, "guide.ass"),
                        "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
                        os.path.join(ROOT, "ep01_guide_with_subtitles.mp4")], check=True)
        print("done")


if __name__ == "__main__":
    main()
