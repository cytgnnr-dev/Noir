"""English AI voiceover with word timings (for animated captions).

Engines, best first:
  elevenlabs - ELEVENLABS_API_KEY (+ optional ELEVENLABS_VOICE_ID), exact character timings
  edge       - Microsoft Edge neural voices via edge-tts (free, needs internet), exact word timings
  flite      - offline fallback built into ffmpeg (robotic), estimated word timings
"""
import base64
import re
import subprocess
from pathlib import Path

import requests

from .config import ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID
from .media import run

EDGE_VOICES = {
    "edge:guy": "en-US-GuyNeural", "edge:christopher": "en-US-ChristopherNeural",
    "edge:andrew": "en-US-AndrewNeural", "edge:eric": "en-US-EricNeural",
    "edge:aria": "en-US-AriaNeural", "edge:jenny": "en-US-JennyNeural", "edge:ryan": "en-GB-RyanNeural",
}
DEFAULT_ELEVEN_VOICE = "pNInz6obpgDQGcFmaJgB"  # ElevenLabs premade voice "Adam"


def available_voices() -> list[dict]:
    v = []
    if ELEVENLABS_API_KEY:
        v.append({"id": "elevenlabs", "name": "ElevenLabs (your key)"})
    v += [{"id": k, "name": f"Edge neural - {n}"} for k, n in EDGE_VOICES.items()]
    v.append({"id": "flite", "name": "Offline robot voice (fallback)"})
    return v


def _to_wav(src: str, dst: str) -> None:
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-ac", "1", "-ar", "48000", dst])


def _eleven(text: str, wav: str) -> list[tuple]:
    voice = ELEVENLABS_VOICE_ID or DEFAULT_ELEVEN_VOICE
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps",
                      headers={"xi-api-key": ELEVENLABS_API_KEY},
                      json={"text": text, "model_id": "eleven_multilingual_v2"}, timeout=60)
    r.raise_for_status()
    j = r.json()
    mp3 = wav + ".mp3"
    Path(mp3).write_bytes(base64.b64decode(j["audio_base64"]))
    _to_wav(mp3, wav)
    al = j.get("alignment") or {}
    chars, st, en = al.get("characters", []), al.get("character_start_times_seconds", []), al.get("character_end_times_seconds", [])
    words, cur, s0, prev_e = [], "", None, 0.0
    for c, s, e in zip(chars, st, en):
        if c.isspace():
            if cur:
                words.append((cur, s0, prev_e))
            cur, s0 = "", None
            continue
        if s0 is None:
            s0 = s
        cur += c
        prev_e = e
    if cur:
        words.append((cur, s0, prev_e))
    return words


def _edge(text: str, wav: str, voice: str) -> list[tuple]:
    import edge_tts
    comm = edge_tts.Communicate(text, voice, rate="+8%", boundary="WordBoundary")
    mp3 = wav + ".mp3"
    words = []
    with open(mp3, "wb") as f:
        for chunk in comm.stream_sync():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                s = chunk["offset"] / 1e7
                words.append((chunk["text"], s, s + chunk["duration"] / 1e7))
    _to_wav(mp3, wav)
    return words


def _flite(text: str, wav: str) -> list[tuple]:
    safe = re.sub(r"[^A-Za-z0-9 .,!?'-]", " ", text).replace("'", "")
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"flite=text='{safe}':voice=slt",
         "-af", "atempo=1.12", "-ac", "1", "-ar", "48000", wav])
    return []


def _estimate(text: str, dur: float) -> list[tuple]:
    ws = text.split()
    total = sum(len(w) + 2 for w in ws) or 1
    t, out = 0.05, []
    for w in ws:
        d = (dur - 0.1) * (len(w) + 2) / total
        out.append((w, t, t + d))
        t += d
    return out


def synth(text: str, wav: str, voice: str = "edge:guy", log=print) -> tuple[float, list[tuple], str]:
    """Return (duration, [(word, start, end)], engine_used)."""
    order = ["flite"] if voice == "flite" else []
    if voice == "elevenlabs" and ELEVENLABS_API_KEY:
        order.append("elevenlabs")
    if voice.startswith("edge:"):
        order.append(voice)
    if voice != "flite":
        if not order or voice == "elevenlabs":
            order.append("edge:guy")
        order.append("flite")
    last = None
    for eng in order:
        try:
            if eng == "elevenlabs":
                words = _eleven(text, wav)
            elif eng.startswith("edge:"):
                words = _edge(text, wav, EDGE_VOICES.get(eng, "en-US-GuyNeural"))
            else:
                words = _flite(text, wav)
            dur = probe_audio(wav)
            if not words:
                words = _estimate(text, dur)
            if eng != order[0]:
                log(f"Voice '{order[0]}' unavailable ({last}); used '{eng}' instead")
            return dur, words, eng
        except Exception as e:  # try next engine
            last = str(e).splitlines()[0][:150]
    raise RuntimeError(f"no TTS engine worked: {last}")


def probe_audio(path: str) -> float:
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                       stdout=subprocess.PIPE, text=True)
    return float(p.stdout.strip() or 0)
