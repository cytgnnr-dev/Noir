"""Pick the most intense window of a clip from its audio energy (crowd roar, impact, laughter)."""
import numpy as np

from .media import decode_audio

HOP = 0.1


def energy_curve(path: str, max_len: float = 900) -> np.ndarray:
    a = decode_audio(path, sr=8000, mono=True, dur=max_len)[:, 0] if path else np.zeros(0)
    n = int(8000 * HOP)
    if a.size < n:
        return np.zeros(0)
    frames = a[: a.size // n * n].reshape(-1, n)
    rms = np.sqrt((frames ** 2).mean(axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    # relative loudness above the clip's median: robust against different recording levels
    rel = np.clip(db - np.median(db), 0, None)
    return rel


def best_window(path: str, clip_dur: float, length: float) -> tuple[float, float]:
    """Return (start, peak_time) in clip seconds. The peak is placed ~65% into the window."""
    e = energy_curve(path)
    if e.size == 0 or float(e.max()) < 3.0:           # silent / flat audio -> take the beginning
        return 0.0, min(clip_dur, length) * 0.6
    if clip_dur <= length + 0.2:
        return 0.0, float(np.argmax(e) * HOP)
    # longer uploads often start/end with a loud channel bumper or outro card: skip those parts
    if clip_dur > 20 and clip_dur - 7 >= length:
        lo, hi = int(4.0 / HOP), int((clip_dur - 3.0) / HOP)
        e = e.copy()
        e[:lo] = 0
        e[hi:] = 0
    win = max(1, int(length / HOP))
    # smoothed energy; weight the later part of the window (build-up -> climax)
    w = np.linspace(0.6, 1.4, win)
    best, best_i = -1.0, 0
    limit = max(1, int((clip_dur - length) / HOP))
    for i in range(0, min(limit, e.size - win) + 1):
        s = float((e[i:i + win] * w).sum())
        if s > best:
            best, best_i = s, i
    start = best_i * HOP
    peak = start + float(np.argmax(e[best_i:best_i + win]) * HOP)
    # nudge so that the peak sits around 65% of the window if there is room
    desired = peak - 0.65 * length
    floor = 4.0 if clip_dur > 20 and clip_dur - 7 >= length else 0.0
    start = float(min(max(floor, desired), max(0.0, clip_dur - length)))
    return start, peak


# ---------------------------------------------------------------- AI moment finder (vision)

MOMENT_SCHEMA = {
    "type": "object",
    "properties": {
        "shows_topic": {"type": "boolean"},
        "start": {"type": "number"},
        "end": {"type": "number"},
        "peak": {"type": "number"},
        "reason": {"type": "string"},
    },
    "required": ["shows_topic", "start", "end", "peak", "reason"],
    "additionalProperties": False,
}


def contact_sheet(path: str, dur: float, out: str, max_frames: int = 48) -> float:
    """Tile of frames with burned-in timestamps. Returns the sampling interval in seconds."""
    import subprocess
    step = max(0.5, dur / max_frames)
    n = min(max_frames, int(dur / step) + 1)
    cols = 8
    rows = (n + cols - 1) // cols
    vf = (f"fps=1/{step:.3f},scale=320:-2,"
          f"drawtext=text='%{{pts\\:hms}}':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.7,"
          f"tile={cols}x{rows}")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-vf", vf,
                    "-frames:v", "1", "-q:v", "4", out], check=True)
    return step


def ai_moment(path: str, dur: float, topic: str, title: str, work_dir: str, log=print):
    """Ask Claude (vision) where the actual moment is. Returns (start, end, peak) or None."""
    from .config import CLAUDE_MODEL, anthropic_available
    if not anthropic_available():
        return None
    import base64
    import json
    import anthropic
    sheet = f"{work_dir}/sheet_{abs(hash(path)) % 10**8}.jpg"
    try:
        step = contact_sheet(path, dur, sheet)
    except Exception as e:
        log(f"Contact sheet failed: {e}")
        return None
    with open(sheet, "rb") as f:
        b64 = base64.standard_b64encode(f.read()).decode()
    prompt = (f"This contact sheet shows a video clip ({dur:.1f}s long), one frame every {step:.2f}s, read left to right, "
              f"top to bottom; each frame has its timestamp (h:mm:ss.mmm) in the top-left corner.\n"
              f"Video title: {title!r}\nIt is a candidate for a \"{topic}\" ranking video.\n"
              "Find the time range of the actual moment the topic is about (real footage of the action), not intros, logos, "
              "channel bumpers, title cards, replays-only parts, talking heads or end screens. "
              "Give start/end in seconds (start of build-up to just after the moment) and peak = the instant of the moment "
              "(impact, goal, fall ...). shows_topic=false if no frame shows such a moment.")
    try:
        client = anthropic.Anthropic()
        resp = client.beta.messages.create(
            model=CLAUDE_MODEL, max_tokens=4000,
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
            output_config={"effort": "low", "format": {"type": "json_schema", "schema": MOMENT_SCHEMA}},
            messages=[{"role": "user", "content": [
                {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": b64}},
                {"type": "text", "text": prompt}]}],
        )
    except Exception as e:
        log(f"AI moment detection skipped: {str(e)[:150]}")
        return None
    if resp.stop_reason in ("refusal", "max_tokens"):
        return None
    r = json.loads("".join(b.text for b in resp.content if b.type == "text"))
    s, e, p = (max(0.0, min(dur, float(r[k]))) for k in ("start", "end", "peak"))
    if not r["shows_topic"] or e - s < 0.5:
        log(f"AI: no clear moment found in '{title[:40]}' ({r['reason'][:80]})")
        return None
    p = min(max(p, s), e)
    log(f"AI moment in '{title[:40]}': {s:.1f}-{e:.1f}s, peak {p:.1f}s ({r['reason'][:80]})")
    return s, e, p


def window_from_moment(moment: tuple, clip_dur: float, length: float) -> tuple[float, float]:
    s, e, p = moment
    # never start before the moment begins (that is where intros/logos are); extend after it instead
    start = max(p - 0.65 * length, s)
    start = float(min(max(0.0, start), max(0.0, clip_dur - length)))
    return start, p
