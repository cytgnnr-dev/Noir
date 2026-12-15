"""Metadata for a single URL (TikTok, Instagram, YouTube, Reddit, X, Vimeo, ... anything yt-dlp knows).
Only reads public metadata; nothing is downloaded here."""
from urllib.parse import urlparse

import yt_dlp

from ..models import Candidate, FREE, PERMISSION

PLATFORMS = {"tiktok": "tiktok", "instagram": "instagram", "youtube": "youtube", "youtu.be": "youtube",
             "reddit": "reddit", "redd.it": "reddit", "twitter": "x", "x.com": "x", "vimeo": "vimeo",
             "streamable": "streamable", "facebook": "facebook", "fb.watch": "facebook",
             "twitch": "twitch", "dailymotion": "dailymotion", "wikimedia": "wikimedia", "archive.org": "archive"}


def platform_of(url: str) -> str:
    host = urlparse(url).netloc.lower()
    for k, v in PLATFORMS.items():
        if k in host:
            return v
    return "web"


def _license(info: dict) -> tuple[str, str]:
    lic = (info.get("license") or "").strip()
    if lic and ("creative commons" in lic.lower() or "cc-by" in lic.lower() or "public domain" in lic.lower()):
        return lic, FREE
    return (lic or "All rights reserved (assumed)"), PERMISSION


def fetch(url: str, timeout: int = 30) -> Candidate:
    opts = {"quiet": True, "no_warnings": True, "skip_download": True, "noplaylist": True,
            "socket_timeout": timeout, "extract_flat": False}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)
    if info.get("_type") == "playlist" and info.get("entries"):
        info = next(e for e in info["entries"] if e)
    lic, reuse = _license(info)
    page = info.get("webpage_url") or url
    up = info.get("uploader") or info.get("channel") or info.get("uploader_id") or ""
    title = info.get("title") or ""
    desc = info.get("description") or ""
    if title == desc:  # tiktok: title == caption
        desc = ""
    c = Candidate(
        platform=platform_of(page), title=title[:200], page_url=page,
        author=("@" + up.lstrip("@")) if up and platform_of(page) in ("tiktok", "instagram") else up,
        author_url=info.get("uploader_url") or info.get("channel_url") or "",
        thumbnail=info.get("thumbnail") or "", description=desc[:600],
        duration=info.get("duration"), views=info.get("view_count"), likes=info.get("like_count"),
        comments=info.get("comment_count"),
        published=(lambda d: f"{d[:4]}-{d[4:6]}-{d[6:]}" if d and len(d) == 8 else "")(info.get("upload_date") or ""),
        license=lic, reuse=reuse, width=info.get("width"), height=info.get("height"),
    )
    if info.get("track") or info.get("artist"):
        c.reasons.append(f"Contains music: {info.get('track') or ''} {('- ' + info['artist']) if info.get('artist') else ''}".strip())
    return c
