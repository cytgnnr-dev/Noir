"""Getting the footage onto disk - only when reuse is allowed.

Allowed:
  * free licence (Creative Commons / public domain) -> downloaded from the official file URL
  * user-provided files (upload)
  * any other clip ONLY after the user confirmed they have the rights holder's permission
    (or own the clip). Without that confirmation the download is refused.
Nothing here bypasses logins, DRM, paywalls or private content: yt-dlp only gets what the
platform serves publicly, with no cookies."""
import time
from pathlib import Path

import yt_dlp

from .config import DOWNLOADS, TOP5_CONTACT
from .models import Candidate, FREE, OWN
from .sources import archive
from .sources.common import session


class NotPermitted(Exception):
    pass


def check_rights(c: Candidate, permission_confirmed: bool) -> None:
    if c.reuse in (FREE, OWN):
        return
    if not permission_confirmed:
        raise NotPermitted(
            f"'{c.title[:60]}' ({c.platform}) is not openly licensed ({c.license}). "
            "Get permission from the rights holder, then tick 'I have permission' for this clip.")


def _http(url: str, dst: Path, retries: int = 4) -> None:
    tmp = dst.with_suffix(".part")
    for attempt in range(retries + 1):
        with session.get(url, stream=True, timeout=60) as r:
            if r.status_code == 429:
                if not TOP5_CONTACT:
                    raise RuntimeError("Download refused (HTTP 429). Set TOP5_CONTACT=<your e-mail or website> in .env - "
                                       "Wikimedia requires contact info in the User-Agent.")
                if attempt < retries:
                    try:
                        wait = float(r.headers.get("Retry-After", ""))
                    except ValueError:
                        wait = 0
                    time.sleep(min(60.0, wait or 5 * (attempt + 1)))
                    continue
            r.raise_for_status()
            with open(tmp, "wb") as f:
                for chunk in r.iter_content(1 << 20):
                    f.write(chunk)
        tmp.rename(dst)
        return


def _ytdlp(url: str, dst_stem: Path) -> Path:
    opts = {
        "quiet": True, "no_warnings": True, "noplaylist": True,
        "outtmpl": str(dst_stem) + ".%(ext)s",
        "format": "bv*[height<=2160][ext=mp4]+ba[ext=m4a]/bv*[height<=2160]+ba/b[height<=2160]/b",
        "merge_output_format": "mp4", "max_filesize": 2000 * 1024 * 1024,
        "socket_timeout": 30, "retries": 3,
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=True)
        fn = Path(ydl.prepare_filename(info))
    for cand in [fn.with_suffix(".mp4"), fn]:
        if cand.exists():
            return cand
    hits = sorted(dst_stem.parent.glob(dst_stem.name + ".*"))
    if not hits:
        raise RuntimeError("download produced no file")
    return hits[0]


def fetch(c: Candidate, permission_confirmed: bool = False, log=print) -> str:
    if c.platform == "upload":
        return c.local_path
    check_rights(c, permission_confirmed)
    stem = DOWNLOADS / c.id
    done = [p for p in DOWNLOADS.glob(c.id + ".*") if p.suffix not in (".part", ".ytdl") and p.stat().st_size > 10000]
    if done:
        return str(done[0])
    if c.platform == "wikimedia" and c.media_url:
        ext = c.media_url.rsplit(".", 1)[-1].split("?")[0][:5]
        dst = stem.with_suffix("." + ext)
        log(f"Downloading {c.title[:50]} from Wikimedia Commons ...")
        _http(c.media_url, dst)
        return str(dst)
    if c.platform == "archive":
        ident = c.page_url.rstrip("/").rsplit("/", 1)[-1]
        url = c.media_url or archive.resolve_media(ident)
        dst = stem.with_suffix(".mp4")
        log(f"Downloading {c.title[:50]} from archive.org ...")
        _http(url, dst)
        return str(dst)
    url = c.original_url or c.page_url
    log(f"Downloading {c.title[:50]} ({c.platform}) ...")
    try:
        return str(_ytdlp(url, stem))
    except Exception:
        if url != c.page_url:
            return str(_ytdlp(c.page_url, stem))
        raise
