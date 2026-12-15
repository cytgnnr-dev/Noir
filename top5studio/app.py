"""Top5Studio - find real clips, approve five, get a finished vertical Top-5 MP4.

Run:  python app.py   then open http://127.0.0.1:8000
"""
import json
import re
import shutil
import time
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from top5 import acquire, discovery, editor, jobs, scoring, transcribe, tts
from top5.config import JOBS, MUSIC_DIR, ROOT, UPLOADS, anthropic_available
from top5.media import probe
from top5.models import Candidate, OWN, FREE
from top5.sources import urlinfo

app = FastAPI(title="Top5Studio")
app.mount("/jobs", StaticFiles(directory=str(JOBS)), name="jobs")
PLATFORM_NAMES = editor.PLATFORM_NAMES


@app.get("/", response_class=HTMLResponse)
def index():
    return (ROOT / "static" / "index.html").read_text(encoding="utf-8")


@app.get("/api/status")
def status():
    music = [p.name for p in sorted(MUSIC_DIR.iterdir()) if p.suffix.lower() in (".mp3", ".wav", ".m4a", ".ogg", ".flac")]
    return {"sources": discovery.source_status(), "voices": tts.available_voices(), "music": music,
            "ai": anthropic_available(), "speech_captions": transcribe.available()}


class SearchReq(BaseModel):
    topic: str
    sources: list[str] = ["web", "youtube", "reddit", "wikimedia", "archive"]
    cc_only: bool = False
    use_ai: bool = True


def _search_job(req: SearchReq, log, progress, job_id):
    log(f"Searching real clips for: {req.topic}")
    progress(0.05)
    r = discovery.discover(req.topic, req.sources, req.cc_only, req.use_ai, log=log)
    log(f"Done: {len(r['candidates'])} candidates, {len(r['selected'])} pre-selected")
    return r


@app.post("/api/search")
def search(req: SearchReq):
    if not req.topic.strip():
        raise HTTPException(400, "topic is empty")
    return {"job": jobs.start("search", _search_job, req)}


class UrlReq(BaseModel):
    url: str
    topic: str = ""


@app.post("/api/import-url")
def import_url(req: UrlReq):
    if not re.match(r"https?://", req.url.strip()):
        raise HTTPException(400, "not a URL")
    try:
        c = urlinfo.fetch(req.url.strip())
    except Exception as e:
        raise HTTPException(422, f"Could not open this URL as a video: {str(e).splitlines()[0][:200]}")
    c.reasons.append("Added by you via URL")
    c.matches_topic = True
    scoring.score_all(req.topic or c.title, [c], use_ai=False)
    return c.to_dict()


@app.post("/api/upload")
async def upload(file: UploadFile = File(...), title: str = Form(""), credit: str = Form("")):
    safe = re.sub(r"[^\w.-]", "_", file.filename or "clip.mp4")[-80:]
    dst = UPLOADS / f"{int(time.time())}_{safe}"
    with open(dst, "wb") as f:
        shutil.copyfileobj(file.file, f)
    try:
        info = probe(str(dst))
    except Exception as e:
        dst.unlink(missing_ok=True)
        raise HTTPException(422, str(e))
    c = Candidate(platform="upload", title=title or Path(safe).stem, page_url=f"upload://{dst.name}",
                  author=credit, local_path=str(dst), duration=info["duration"], width=info["width"],
                  height=info["height"], license="Provided by you (you confirm you hold the rights)", reuse=OWN)
    c.matches_topic = True
    c.reasons.append("Your own file")
    return c.to_dict()


class ClipSel(BaseModel):
    candidate: dict
    rank: int
    permission: bool = False
    label: str = ""
    caption: str = ""
    start: float | None = None


class RenderReq(BaseModel):
    topic: str
    clips: list[ClipSel]
    target: float = 50
    voiceover: bool = True
    voice: str = "edge:guy"
    music: str = "piano"
    speech_captions: bool = True
    intro: bool = True
    header: str = ""
    ai_moments: bool = True


def credit_line(c: Candidate) -> str:
    plat = PLATFORM_NAMES.get(c.platform, c.platform)
    who = c.author or "unknown"
    s = f"Video: {who}" + (f" · {plat}" if plat else "")
    if c.reuse == FREE:
        s += f" · {c.license}"
    return s[:90]


def _render_job(req: RenderReq, log, progress, job_id):
    job_dir = JOBS / job_id
    job_dir.mkdir(parents=True, exist_ok=True)
    items, credits = [], []
    for i, sel in enumerate(sorted(req.clips, key=lambda s: -s.rank)):
        c = Candidate.from_dict(sel.candidate)
        path = acquire.fetch(c, sel.permission, log=log)
        progress(0.02 + 0.1 * (i + 1) / len(req.clips))
        items.append({"rank": sel.rank, "path": path, "label": sel.label or c.label, "caption": sel.caption or c.caption,
                      "credit": credit_line(c), "start": sel.start, "title": c.title})
        credits.append({"rank": sel.rank, "title": c.title, "platform": PLATFORM_NAMES.get(c.platform, c.platform),
                        "author": c.author, "author_url": c.author_url, "url": c.page_url,
                        "original_url": c.original_url, "license": c.license, "license_url": c.license_url,
                        "reuse_basis": {"free": "open licence", "own": "provided by user (rights confirmed by user)",
                                        "permission": "permission from rights holder confirmed by user"}[c.reuse]})
    s = editor.Settings(target=max(35.0, min(60.0, req.target)), voiceover=req.voiceover, voice=req.voice,
                        music=req.music, speech_captions=req.speech_captions, intro=req.intro, header=req.header,
                        ai_moments=req.ai_moments)

    def p2(x):
        progress(0.12 + 0.88 * x)
    res = editor.make_video(job_dir, req.topic, items, s, log=log, progress=p2)
    credits.sort(key=lambda c: -c["rank"])
    lines = [f"{req.topic} - sources & credits", ""]
    for c in credits:
        lines.append(f"#{c['rank']}  {c['title']}")
        lines.append(f"    by {c['author'] or 'unknown'} on {c['platform']}: {c['url']}")
        if c["original_url"]:
            lines.append(f"    original: {c['original_url']}")
        lines.append(f"    licence: {c['license']} {c['license_url']}".rstrip())
        lines.append(f"    reuse basis: {c['reuse_basis']}")
    lines += ["", f"Voiceover: AI-generated ({res['voice_engine']})", f"Music: {res['music']}",
              "Sound effects: generated by Top5Studio"]
    short = " | ".join(f"#{c['rank']} {c['author'] or c['platform']} ({c['platform']})" for c in credits)
    lines += ["", "Short credit for the post description:", f"Clips: {short}"]
    (job_dir / "credits.txt").write_text("\n".join(lines), encoding="utf-8")
    (job_dir / "sources.json").write_text(json.dumps({"topic": req.topic, "clips": credits, "render": res}, indent=2),
                                          encoding="utf-8")
    log(f"Finished: {res['duration']}s {res['width']}x{res['height']}")
    return {**res, "video": f"/jobs/{job_id}/final.mp4", "thumb": f"/jobs/{job_id}/thumb.jpg",
            "credits": f"/jobs/{job_id}/credits.txt", "sources": f"/jobs/{job_id}/sources.json",
            "credits_text": "\n".join(lines)}


@app.post("/api/render")
def render(req: RenderReq):
    ranks = sorted(c.rank for c in req.clips)
    if ranks != [1, 2, 3, 4, 5]:
        raise HTTPException(400, "Select exactly five clips and give each a rank 1-5.")
    for sel in req.clips:
        c = Candidate.from_dict(sel.candidate)
        try:
            acquire.check_rights(c, sel.permission)
        except acquire.NotPermitted as e:
            raise HTTPException(403, str(e))
    return {"job": jobs.start("render", _render_job, req)}


@app.get("/api/jobs/{jid}")
def job(jid: str):
    j = jobs.get(jid)
    if not j:
        raise HTTPException(404, "unknown job")
    return j


_thumbs: dict[str, tuple[bytes, str]] = {}


@app.get("/api/thumb")
def thumb(url: str):
    """Thumbnails via the server: some CDNs (e.g. TikTok) refuse hot-linking from the browser."""
    if not re.match(r"https?://", url):
        raise HTTPException(400)
    if url not in _thumbs:
        from top5.sources.common import session
        try:
            r = session.get(url, timeout=15)
            r.raise_for_status()
        except Exception:
            raise HTTPException(502)
        ct = r.headers.get("content-type", "image/jpeg")
        if not ct.startswith("image/") or len(r.content) > 5_000_000:
            raise HTTPException(415)
        if len(_thumbs) > 500:
            _thumbs.clear()
        _thumbs[url] = (r.content, ct)
    data, ct = _thumbs[url]
    return Response(data, media_type=ct, headers={"Cache-Control": "max-age=86400"})


@app.get("/download/{jid}")
def download(jid: str):
    f = JOBS / re.sub(r"\W", "", jid) / "final.mp4"
    if not f.exists():
        raise HTTPException(404)
    return FileResponse(f, media_type="video/mp4", filename=f"top5-{jid}.mp4")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
