"""Small ffmpeg/ffprobe helpers and numpy audio I/O."""
import json
import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 48000


def run(cmd: list[str], cwd: str | None = None) -> None:
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, cwd=cwd)
    if p.returncode != 0:
        tail = "\n".join(p.stderr.strip().splitlines()[-12:])
        raise RuntimeError(f"ffmpeg failed ({cmd[0]}):\n{tail}")


def probe(path: str) -> dict:
    p = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", path],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"not a readable media file: {path}")
    d = json.loads(p.stdout)
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), None)
    a = next((s for s in d.get("streams", []) if s.get("codec_type") == "audio"), None)
    if not v:
        raise RuntimeError(f"no video stream in {path}")
    w, h = int(v["width"]), int(v["height"])
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd:
            rot = int(sd["rotation"])
    rot = int(v.get("tags", {}).get("rotate", rot) or 0)
    if abs(rot) % 180 == 90:
        w, h = h, w
    sar = v.get("sample_aspect_ratio", "1:1")
    try:
        n, dd = (int(x) for x in sar.split(":"))
        if n and dd:
            w = int(round(w * n / dd))
    except ValueError:
        pass
    dur = float(d.get("format", {}).get("duration") or v.get("duration") or 0)
    return {"width": w, "height": h, "duration": dur, "has_audio": a is not None}


def decode_audio(path: str, sr: int = SR, start: float = 0.0, dur: float | None = None, mono: bool = False) -> np.ndarray:
    """Decode to float32 array (n, channels). Returns zeros-length array if there is no audio."""
    ch = 1 if mono else 2
    cmd = ["ffmpeg", "-v", "error", "-nostdin"]
    if start:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", path]
    if dur:
        cmd += ["-t", f"{dur:.3f}"]
    cmd += ["-vn", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    a = np.frombuffer(p.stdout, dtype=np.float32)
    return a.reshape(-1, ch).copy() if a.size else np.zeros((0, ch), np.float32)


def write_wav(path: str | Path, a: np.ndarray, sr: int = SR) -> None:
    a = np.clip(a, -1, 1)
    if a.ndim == 1:
        a = a[:, None]
    with wave.open(str(path), "wb") as w:
        w.setnchannels(a.shape[1])
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((a * 32767).astype("<i2").tobytes())
