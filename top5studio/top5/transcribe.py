"""Optional: transcribe the clips' original speech (like the reference format's captions).
Uses faster-whisper if installed; silently does nothing otherwise."""
from .config import WHISPER_MODEL
from .media import decode_audio

_model = None


def available() -> bool:
    try:
        import faster_whisper  # noqa: F401
        return True
    except ImportError:
        return False


def words(path: str, start: float, dur: float, log=print) -> list[tuple]:
    """[(word, t0, t1)] relative to `start`."""
    global _model
    if not available():
        return []
    from faster_whisper import WhisperModel
    if _model is None:
        log(f"Loading speech-to-text model '{WHISPER_MODEL}' (first run downloads it) ...")
        _model = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8")
    a = decode_audio(path, sr=16000, start=start, dur=dur, mono=True)
    if a.size == 0:
        return []
    segs, _ = _model.transcribe(a[:, 0], language="en", word_timestamps=True, vad_filter=True,
                                condition_on_previous_text=False)
    out = []
    for s in segs:
        if s.no_speech_prob > 0.6:
            continue
        for w in s.words or []:
            t = w.word.strip()
            if t and w.probability > 0.3:
                out.append((t, float(w.start), float(w.end)))
    return out
