"""Automatic vertical (1080x1920) Top-5 editor built on ffmpeg.

Layout follows the common "ranking" short-form format: title on top with highlighted keywords,
ranking list 1-5 that fills in as clips are revealed, the real footage in the middle on a blurred
copy of itself, word-by-word captions, source credit under the clip.
"""
from __future__ import annotations

import math
import re
import shutil
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from . import analysis, sounds, transcribe, tts
from .config import FONTS_DIR, MUSIC_DIR
from .media import SR, decode_audio, probe, run, write_wav
from .sources.common import keywords, search_query

W, H = 1080, 1920                  # layout coordinate system (also the ASS PlayRes)
K = 2                              # render scale -> output is always 4K vertical (2160x3840)
OUT_W, OUT_H, FPS = W * K, H * K, 60
FG_TOP = 850                       # top edge of landscape footage
ROW_Y = [432, 528, 624, 720, 816]  # y centres of ranking rows 1..5
FONT = "Poppins ExtraBold"
FONT_B = "Poppins Bold"

# ASS colours (&HAABBGGRR)
WHITE, BLACK, BLUE, YELLOW = "&H00FFFFFF", "&H00000000", "&H00FF8A1E", "&H0000E1FF"
RANK_COL = {1: "&H0021D2FF", 2: "&H00E6E6E6", 3: "&H003C8AE0", 4: WHITE, 5: WHITE}

PLATFORM_NAMES = {"youtube": "YouTube", "tiktok": "TikTok", "instagram": "Instagram", "reddit": "Reddit",
                  "wikimedia": "Wikimedia Commons", "archive": "Internet Archive", "x": "X", "upload": "",
                  "vimeo": "Vimeo", "streamable": "Streamable", "facebook": "Facebook", "web": ""}


def nframes(d: float) -> int:
    return max(1, int(round(d * FPS)))


@dataclass
class Clip:
    rank: int
    path: str
    label: str
    caption: str
    credit: str
    start: float | None = None
    info: dict = field(default_factory=dict)
    peak: float = 0.0
    win_start: float = 0.0
    title: str = ""
    moment: tuple | None = None      # (start, end, peak) found by AI vision


@dataclass
class Part:
    clip: Clip
    src_start: float
    dur: float                     # output duration (frame exact)
    speed: float = 1.0
    flash: bool = True
    kind: str = "main"             # intro | main | replay
    t0: float = 0.0                # position on the timeline


@dataclass
class Settings:
    target: float = 50.0
    voiceover: bool = True
    voice: str = "edge:guy"
    music: str = "piano"           # piano | pulse | none | file name in assets/music
    speech_captions: bool = True   # transcribe original audio (needs faster-whisper)
    intro: bool = True
    header: str = ""
    ai_moments: bool = True        # let Claude look at the frames to find the actual moment


def layout(info: dict) -> dict:
    ar = info["width"] / max(1, info["height"])
    if ar < 0.8:  # portrait footage fills the whole frame
        sw = W if ar <= W / H else int(math.ceil(H * ar / 2) * 2)
        return {"mode": "full", "scale_w": sw, "fw": W, "fh": H, "y": 0, "cap_y": 1470, "credit_y": 1560, "center": 1180}
    fh = int(round(W / ar / 2) * 2)
    fh = min(fh, 1040)
    y = FG_TOP if FG_TOP + fh <= 1800 else 1800 - fh
    return {"mode": "fit", "scale_w": W, "fw": W, "fh": fh, "y": y, "cap_y": y + fh - 28,
            "credit_y": y + fh + 56, "center": y + fh // 2}


# ------------------------------------------------------------------ rendering

def render_part(p: Part, out: str) -> None:
    c, L = p.clip, layout(p.clip.info)
    D = nframes(p.dur) / FPS
    src_len = D * p.speed + 0.3
    peak_rel = (c.peak - p.src_start) / p.speed if p.kind != "intro" else D * 0.5
    zoom = f"(1+0.05*t/{D:.3f}+0.07*exp(-t*7)"
    if 0 < peak_rel < D:
        zoom += f"+0.10*exp(-pow((t-{peak_rel:.3f})/0.35,2))"
    zoom += ")"
    sw = L["scale_w"] * K
    fg = (f"scale=w='2*trunc({sw}*{zoom}/2)':h=-2:eval=frame:flags=lanczos,"
          f"crop={L['fw'] * K}:{L['fh'] * K}")
    speed = f"setpts={1 / p.speed:.4f}*PTS," if p.speed != 1 else ""
    flash = ",fade=t=in:st=0:d=0.2:color=white" if p.flash else ""
    vf = (f"[0:v]setsar=1,{speed}fps={FPS},split=2[a][b];"
          f"[a]scale=360:640:force_original_aspect_ratio=increase,crop=360:640,gblur=sigma=9,"
          f"scale={OUT_W}:{OUT_H},eq=brightness=0.06:saturation=1.15[bg];"
          f"[b]{fg}[fg];"
          f"[bg][fg]overlay=x=(W-w)/2:y={L['y'] * K}{flash},setsar=1,format=yuv420p,"
          f"tpad=stop_mode=clone:stop_duration=3,trim=duration={D:.4f},setpts=PTS-STARTPTS[v]")
    has_a = c.info.get("has_audio")
    atempo = f"atempo={1 / p.speed:.4f}," if p.speed != 1 else ""
    a_in = "[0:a]" if has_a else "[1:a]"
    af = (f"{a_in}{atempo}aresample={SR},aformat=sample_fmts=fltp:channel_layouts=stereo,"
          f"loudnorm=I=-18:TP=-2:LRA=11,aresample={SR},apad,atrim=duration={D:.4f},asetpts=PTS-STARTPTS[a]")
    cmd = ["ffmpeg", "-y", "-v", "error", "-nostdin", "-ss", f"{p.src_start:.3f}", "-t", f"{src_len:.3f}", "-i", c.path]
    if not has_a:
        cmd += ["-f", "lavfi", "-t", f"{D + 0.5:.3f}", "-i", f"anullsrc=r={SR}:cl=stereo"]
    cmd += ["-filter_complex", vf + ";" + af, "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-r", str(FPS),
            "-c:a", "pcm_s16le", "-ar", str(SR), "-ac", "2", out]
    run(cmd)


# ------------------------------------------------------------------ subtitles (ASS)

def _esc(s: str) -> str:
    return s.replace("\\", "/").replace("{", "(").replace("}", ")").replace("\n", " ")


def _ts(t: float) -> str:
    t = max(0.0, t)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def header_text(topic: str, custom: str = "") -> str:
    if custom.strip():
        return custom.strip()
    words = search_query(topic).split()
    words = [w if (w.isupper() and len(w) > 1) else w.lower() for w in words]
    return "Ranking the top 5 " + " ".join(words)


def _header(text: str, kws: set[str]) -> str:
    """Highlight the topic phrase (first..last keyword) in blue, like the reference format."""
    ws = text.split()
    idx = [i for i, w in enumerate(ws) if re.sub(r"[^\w']", "", w).lower() in kws]
    out = []
    for i, w in enumerate(ws):
        if idx and idx[0] <= i <= idx[-1]:
            out.append(f"{{\\c{BLUE}}}{_esc(w)}{{\\c{WHITE}}}")
        else:
            out.append(_esc(w))
    return " ".join(out)


def _chunks(words: list[tuple]) -> list[list[tuple]]:
    out, cur = [], []
    for w in words:
        if cur and (len(cur) >= 3 or w[1] - cur[-1][2] > 0.45 or re.search(r"[.!?,]$", cur[-1][0])):
            out.append(cur)
            cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


def build_ass(path: str, total: float, header: str, topic: str, clips: dict[int, Clip],
              parts: list[Part], seg_start: dict[int, float], seg_end: dict[int, float],
              cap_words: list[tuple], outro: tuple | None) -> None:
    kws = set(keywords(topic))
    st = [
        f"Style: Header,{FONT},118,{WHITE},{WHITE},{BLACK},&H80000000,0,0,0,0,100,100,0,0,1,5,3,8,60,60,150,1",
        f"Style: Row,{FONT},128,{WHITE},{WHITE},{BLACK},&H80000000,0,0,0,0,100,100,0,0,1,5,3,4,0,0,0,1",
        f"Style: Label,{FONT},82,{WHITE},{WHITE},{BLACK},&H80000000,0,0,0,0,100,100,0,0,1,4,2,4,0,0,0,1",
        f"Style: Big,{FONT},300,{WHITE},{WHITE},{BLACK},&H90000000,0,0,0,0,100,100,0,0,1,12,6,5,0,0,0,1",
        f"Style: Cap,{FONT},66,{WHITE},{WHITE},{BLACK},&H80000000,0,0,0,0,100,100,0,0,1,5,2,2,40,40,0,1",
        f"Style: Credit,{FONT_B},40,&H10FFFFFF,{WHITE},&H40000000,&H00000000,0,0,0,0,100,100,0,0,1,2,0,1,40,40,0,1",
        f"Style: Tag,{FONT},60,{WHITE},{WHITE},&H003030E0,&H003030E0,0,0,0,0,100,100,2,0,3,12,0,9,0,0,0,1",
        f"Style: Outro,{FONT},92,{WHITE},{WHITE},{BLACK},&H80000000,0,0,0,0,100,100,0,0,1,5,3,5,60,60,0,1",
    ]
    ev = []

    def add(start, end, style, text, layer=0):
        if end - start > 0.02:
            ev.append(f"Dialogue: {layer},{_ts(start)},{_ts(end)},{style},,0,0,0,,{text}")

    add(0, total, "Header", _header(header, kws))
    for r in range(1, 6):
        add(0, total, "Row", f"{{\\an4\\pos(60,{ROW_Y[r - 1]})\\c{RANK_COL[r]}}}{r}.")
    for r, c in clips.items():
        t0, t1 = seg_start[r], seg_end[r]
        y = ROW_Y[r - 1]
        lab = _esc(c.label)
        add(t0, t1, "Label", f"{{\\an4\\pos(168,{y})\\c{YELLOW}\\fad(120,0)\\fscx135\\fscy135\\t(0,220,\\fscx100\\fscy100)}}{lab}", 1)
        add(t1, total, "Label", f"{{\\an4\\pos(168,{y})}}{lab}", 1)
        L = layout(c.info)
        add(t0, t0 + 1.05, "Big", f"{{\\an5\\pos(540,{L['center']})\\c{RANK_COL[r]}\\fscx40\\fscy40"
                                   f"\\t(0,130,\\fscx118\\fscy118)\\t(130,240,\\fscx100\\fscy100)\\fad(0,300)}}#{r}", 3)
        add(t0, t1, "Credit", f"{{\\an1\\pos(40,{L['credit_y']})}}{_esc(c.credit)}", 1)
    for p in parts:
        if p.kind == "replay":
            L = layout(p.clip.info)
            add(p.t0 + 0.1, p.t0 + p.dur, "Tag", f"{{\\an9\\pos(1040,{L['y'] + 30 if L['mode'] == 'fit' else 960})}}REPLAY 0.5x", 2)
    # captions
    def cap_y(t):
        for p in parts:
            if p.t0 <= t < p.t0 + p.dur:
                return layout(p.clip.info)["cap_y"]
        return 1460
    chunks = _chunks(cap_words)
    for ci, ch in enumerate(chunks):
        end_chunk = ch[-1][2] + 0.25
        if ci + 1 < len(chunks):
            end_chunk = min(end_chunk, chunks[ci + 1][0][1])
        for i, (w, s, e) in enumerate(ch):
            nxt = ch[i + 1][1] if i + 1 < len(ch) else end_chunk
            txt = []
            for j, (w2, _, _) in enumerate(ch):
                w2 = _esc(w2.upper())
                if j == i:
                    txt.append(f"{{\\c{YELLOW}\\fscx112\\fscy112\\t(0,90,\\fscx100\\fscy100)}}{w2}{{\\c{WHITE}\\fscx100\\fscy100}}")
                else:
                    txt.append(w2)
            add(s, nxt, "Cap", f"{{\\an2\\pos(540,{cap_y(s)})}}" + " ".join(txt), 4)
    if outro:
        text, s, e = outro
        add(s, total, "Outro", f"{{\\an5\\pos(540,1640)\\fad(200,0)}}{_esc(text)}", 5)
    head = (
        "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n"
        "ScaledBorderAndShadow: yes\nYCbCr Matrix: TV.709\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, "
        "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, "
        "MarginL, MarginR, MarginV, Encoding\n" + "\n".join(st) +
        "\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    Path(path).write_text(head + "\n".join(ev) + "\n", encoding="utf-8")


# ------------------------------------------------------------------ audio mix

def _place(track: np.ndarray, snd: np.ndarray, t: float, gain: float = 1.0) -> None:
    s = int(t * SR)
    if s >= track.shape[0] or s + snd.shape[0] <= 0:
        return
    if s < 0:
        snd, s = snd[-s:], 0
    e = min(track.shape[0], s + snd.shape[0])
    if snd.ndim == 1:
        snd = snd[:, None]
    track[s:e] += snd[: e - s] * gain


def _music(choice: str, total: float) -> tuple[np.ndarray, str]:
    if choice == "none":
        return np.zeros((int(total * SR), 2), np.float32), "none"
    f = MUSIC_DIR / choice
    if choice not in ("piano", "pulse") and f.is_file():
        m = decode_audio(str(f))
        if m.shape[0] > SR:
            reps = int(math.ceil(total * SR / m.shape[0]))
            return np.tile(m, (reps, 1))[: int(total * SR)], f"{choice} (from assets/music)"
    gen = sounds.pulse_music if choice == "pulse" else sounds.piano_music
    m = gen(total)
    return np.repeat(m[:, None], 2, axis=1), f"generated {('suspense pulse' if choice == 'pulse' else 'piano')} (Top5Studio, no third-party rights)"


def _rms(a: np.ndarray) -> float:
    a = a[np.abs(a) > 1e-4] if a.size else a
    return float(np.sqrt((a ** 2).mean())) if a.size else 0.0


def mix_audio(base_audio: np.ndarray, vo: np.ndarray, sfx: np.ndarray, music: np.ndarray) -> np.ndarray:
    n = base_audio.shape[0]
    for arr in (vo, sfx, music):
        assert arr.shape[0] >= n
    vo, sfx, music = vo[:n], sfx[:n], music[:n]
    if _rms(vo) > 0:
        vo = vo * (0.14 / _rms(vo))
    if _rms(music) > 0:
        music = music * (0.045 / _rms(music))
    # ducking mask from the voice
    env = np.abs(vo[:, 0])
    k = int(0.05 * SR)
    env = np.convolve(env, np.ones(k) / k, mode="same")
    mask = (env > 0.01).astype(np.float32)
    k2 = int(0.25 * SR)
    mask = np.clip(np.convolve(mask, np.ones(k2) / k2 * 2, mode="same"), 0, 1)[:, None]
    fade = np.ones((n, 1), np.float32)
    fl = min(n, int(1.5 * SR))
    fade[-fl:, 0] = np.linspace(1, 0, fl)
    mix = base_audio * 0.85 * (1 - 0.6 * mask) + music * fade * (1 - 0.55 * mask) + vo + sfx * 0.8
    peak = float(np.abs(mix).max() or 1)
    return (mix / max(1.0, peak / 0.98)).astype(np.float32)


# ------------------------------------------------------------------ planning

def plan(clips: dict[int, Clip], vo_dur: dict, s: Settings, log) -> tuple[list[Part], float]:
    intro_len = 0.0
    if s.intro:
        intro_len = max(2.0, vo_dur.get("hook", 0) + 0.45) if s.voiceover else 2.0
    budget = s.target - intro_len
    weights = {5: 1.0, 4: 1.0, 3: 1.0, 2: 1.1, 1: 1.35}
    wsum = sum(weights[r] for r in clips)
    want, mins = {}, {}
    for r in clips:
        mins[r] = max(4.0, 0.3 + vo_dur.get(r, 0) + 1.6)
        if r == 1 and s.voiceover:
            mins[r] += vo_dur.get("outro", 0) + 0.8
        want[r] = max(budget * weights[r] / wsum, mins[r])
    # available footage per clip
    avail = {}
    for r, c in clips.items():
        st = c.start or 0.0
        avail[r] = max(0.5, c.info["duration"] - st - 0.05)
    main, replay = {}, {}
    for r in clips:
        main[r] = min(want[r], avail[r])
        short = want[r] - main[r]
        replay[r] = min(short, 3.2) if short > 0.6 and avail[r] >= 1.6 else 0.0
    # redistribute what is still missing to clips that have spare footage
    missing = sum(want[r] - main[r] - replay[r] for r in clips)
    for _ in range(3):
        if missing <= 0.1:
            break
        spare = [r for r in clips if avail[r] - main[r] > 0.5]
        if not spare:
            break
        each = missing / len(spare)
        for r in spare:
            add = min(each, avail[r] - main[r])
            main[r] += add
            missing -= add
    total = intro_len + sum(main[r] + replay[r] for r in clips)
    if total > 60:
        over = total - 60
        flex = {r: max(0.0, main[r] + replay[r] - mins[r]) for r in clips}
        fs = sum(flex.values()) or 1
        for r in clips:
            cut = over * flex[r] / fs
            take = min(cut, replay[r])
            replay[r] -= take
            main[r] -= cut - take
    # window selection (most intense part of each clip)
    parts: list[Part] = []
    for r in sorted(clips, reverse=True):
        c = clips[r]
        if c.start is not None:
            c.win_start = c.start
            c.peak = c.start + main[r] * 0.6
        elif c.moment:
            c.win_start, c.peak = analysis.window_from_moment(c.moment, c.info["duration"], main[r])
        else:
            c.win_start, c.peak = analysis.best_window(c.path, c.info["duration"], main[r])
        c.win_start = min(c.win_start, max(0.0, c.info["duration"] - main[r] - 0.05))
    if intro_len:
        order = [r for r in (3, 2, 4, 1) if r in clips]
        d = intro_len / len(order)
        for r in order:
            c = clips[r]
            st = max(0.0, min(c.peak - d / 2, c.info["duration"] - d - 0.05))
            parts.append(Part(c, st, d, flash=True, kind="intro"))
    for r in sorted(clips, reverse=True):
        c = clips[r]
        parts.append(Part(c, c.win_start, main[r], kind="main"))
        if replay[r] > 0.3:
            src = max(0.0, min(c.peak - replay[r] / 4, c.info["duration"] - replay[r] / 2 - 0.05))
            parts.append(Part(c, src, replay[r], speed=0.5, kind="replay"))
    t = 0.0
    for p in parts:
        p.dur = nframes(p.dur) / FPS
        p.t0 = t
        t += p.dur
    return parts, t


# ------------------------------------------------------------------ main entry

def make_video(job_dir: Path, topic: str, items: list[dict], s: Settings, log=print, progress=lambda x: None) -> dict:
    """items: [{rank, path, label, caption, credit, start}] -> renders job_dir/final.mp4."""
    job_dir = Path(job_dir).resolve()
    job_dir.mkdir(parents=True, exist_ok=True)
    work = job_dir / "work"
    work.mkdir(exist_ok=True)
    clips: dict[int, Clip] = {}
    for it in items:
        c = Clip(rank=int(it["rank"]), path=it["path"], label=it.get("label") or "", caption=it.get("caption") or "",
                 credit=it.get("credit") or "", start=it.get("start"), title=it.get("title") or "")
        c.info = probe(c.path)
        if c.start is not None and c.start >= c.info["duration"] - 1:
            c.start = None
        clips[c.rank] = c
    if sorted(clips) != [1, 2, 3, 4, 5]:
        raise ValueError("exactly five clips ranked 1-5 are required")
    query = search_query(topic)
    header = header_text(topic, s.header)

    # 1) voiceover
    lines = {}
    if s.voiceover:
        lines["hook"] = f"Ranking the top five {query}."
        for r, c in clips.items():
            word = ["", "one", "two", "three", "four", "five"][r]
            body = c.caption.strip() or c.label.strip()
            lines[r] = f"Number {word}." + (f" {body.rstrip('.')}." if body else "")
        lines["outro"] = "Which one would you rank number one? Comment below."
    vo_dur, vo_words, vo_files, engine = {}, {}, {}, ""
    for k, text in lines.items():
        f = str(work / f"vo_{k}.wav")
        d, words, engine = tts.synth(text, f, s.voice, log)
        vo_dur[k], vo_words[k], vo_files[k] = d, words, f
    if lines:
        log(f"Voiceover generated with {engine}")
    progress(0.15)

    # 2) find the actual moment in each clip (AI vision on a contact sheet), else audio analysis
    if s.ai_moments:
        from concurrent.futures import ThreadPoolExecutor
        todo = [c for c in clips.values() if c.start is None and c.info["duration"] > 12]
        with ThreadPoolExecutor(5) as ex:
            res = list(ex.map(lambda c: analysis.ai_moment(c.path, c.info["duration"], topic, c.title or c.label,
                                                           str(work), log), todo))
        for c, m in zip(todo, res):
            c.moment = m

    # 3) timeline
    parts, total = plan(clips, vo_dur, s, log)
    log(f"Timeline: {total:.1f}s, {len(parts)} cuts")
    if total < 35:
        log(f"Warning: the selected clips only provide {total:.1f}s of footage (target 35-60s).")

    # 3) render parts
    files = []
    for i, p in enumerate(parts):
        f = str(work / f"part_{i:02d}.mkv")
        render_part(p, f)
        files.append(f)
        progress(0.15 + 0.55 * (i + 1) / len(parts))
    (work / "list.txt").write_text("".join(f"file '{Path(f).name}'\n" for f in files))
    base = str(work / "base.mkv")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"), "-c", "copy", base])

    seg_start, seg_end = {}, {}
    for p in parts:
        if p.kind == "intro":
            continue
        r = p.clip.rank
        seg_start.setdefault(r, p.t0)
        seg_end[r] = p.t0 + p.dur

    # 4) audio tracks
    base_audio = decode_audio(base)
    n = base_audio.shape[0]
    vo = np.zeros((n + SR, 1), np.float32)
    words_abs, vo_ranges = [], []
    outro = None
    for k in lines:
        if k == "hook":
            t = 0.15
        elif k == "outro":
            t = total - vo_dur[k] - 0.35
        else:
            t = seg_start[k] + 0.3
        a = decode_audio(vo_files[k], mono=True)
        _place(vo, a, t)
        vo_ranges.append((t, t + vo_dur[k]))
        words_abs += [(w, t + s0, t + e0) for (w, s0, e0) in vo_words[k]]
        if k == "outro":
            outro = ("Which one is YOUR #1?", t, t + vo_dur[k])
    if not s.voiceover:
        outro = ("Which one is YOUR #1?", total - 2.8, total)
    # original speech captions (outside the voiceover)
    if s.speech_captions and transcribe.available():
        for p in parts:
            if p.kind != "main":
                continue
            try:
                ws = transcribe.words(p.clip.path, p.src_start, p.dur, log)
            except Exception as e:
                log(f"Transcription skipped: {e}")
                break
            for w, a0, a1 in ws:
                t0, t1 = p.t0 + a0, p.t0 + a1
                if t1 > p.t0 + p.dur:
                    continue
                if any(t0 < e + 0.25 and t1 > s0 - 0.25 for s0, e in vo_ranges):
                    continue
                words_abs.append((w, t0, t1))
    words_abs.sort(key=lambda w: w[1])
    progress(0.78)

    sfx = np.zeros((n + SR * 3, 2), np.float32)
    wh, ht, rs, pp = sounds.whoosh(), sounds.hit(), sounds.riser(), sounds.pop()
    for p in parts:
        if p.t0 > 0:
            _place(sfx, np.repeat(wh[:, None], 2, 1), p.t0 - 0.22, 0.45 if p.kind == "intro" else 0.8)
    for r, t in seg_start.items():
        _place(sfx, np.repeat(ht[:, None], 2, 1), t, 1.0 if r == 1 else 0.6)
        _place(sfx, np.repeat(pp[:, None], 2, 1), t + 0.05, 0.5)
    if 1 in seg_start:
        _place(sfx, np.repeat(rs[:, None], 2, 1), seg_start[1] - rs.size / SR, 0.55)
    music, music_desc = _music(s.music, n / SR + 1)
    if music.shape[0] < n:
        music = np.pad(music, ((0, n - music.shape[0]), (0, 0)))
    vo2 = np.repeat(vo, 2, axis=1)
    mix = mix_audio(base_audio, vo2, sfx, music)
    write_wav(work / "mix.wav", mix)

    # 5) subtitles + final encode
    build_ass(str(work / "subs.ass"), total, header, topic, clips, parts, seg_start, seg_end, words_abs, outro)
    fonts = str(FONTS_DIR).replace("\\", "/").replace(":", "\\:")
    out = job_dir / "final.mp4"
    run(
        ["ffmpeg", "-y", "-v", "error", "-nostdin", "-i", base, "-i", str(work / "mix.wav"),
         "-filter_complex",
         f"[0:v]subtitles=filename=work/subs.ass:fontsdir='{fonts}',setsar=1[v];"
         f"[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample={SR}[a]",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast", "-crf", "18",
         "-profile:v", "high", "-level", "5.2", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", "-shortest", str(out)], cwd=str(job_dir))
    progress(0.97)
    thumb = job_dir / "thumb.jpg"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{seg_start[1] + 1.2:.2f}", "-i", str(out), "-frames:v", "1", str(thumb)])
    info = probe(str(out))
    if not getattr(make_video, "keep_work", False):
        shutil.rmtree(work, ignore_errors=True)
    return {"duration": round(info["duration"], 2), "width": info["width"], "height": info["height"],
            "voice_engine": engine if lines else "none", "music": music_desc,
            "segments": {r: [round(seg_start[r], 2), round(seg_end[r], 2)] for r in sorted(seg_start)}}
