"""Wikimedia Commons: freely licensed real footage with machine-readable licences."""
from ..models import Candidate, FREE
from .common import get_json, keywords, search_query, strip_html

API = "https://commons.wikimedia.org/w/api.php"


def _variants(topic: str) -> list[str]:
    """Commons search ANDs all words; fall back to fewer words (adjectives first) if nothing matches."""
    kws = keywords(topic)
    v = [search_query(topic), " ".join(kws), " ".join(kws[1:]), " ".join(kws[-2:]), kws[-1] if kws else ""]
    out = []
    for x in v:
        if x and x not in out:
            out.append(x)
    return out


def _query(q: str, limit: int) -> dict:
    params = {
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": f"{q} filetype:video", "gsrnamespace": 6, "gsrlimit": limit,
        "prop": "imageinfo|videoinfo", "iiprop": "url|size|mediatype|extmetadata",
        "viprop": "derivatives", "iiurlwidth": 640,
    }
    return (get_json(API, params=params).get("query", {}) or {}).get("pages", {}) or {}


def search(topic: str, limit: int = 30) -> list[Candidate]:
    pages: dict = {}
    for q in _variants(topic):
        for k, v in _query(q, limit).items():
            pages.setdefault(k, v)
        if len(pages) >= 12:
            break
    out = []
    for page in pages.values():
        ii = (page.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {})
        lic = meta.get("LicenseShortName", {}).get("value", "")
        if not lic:
            continue
        # prefer a web-friendly transcode (mp4/webm, up to 2160p) over the (possibly huge) original
        media = ii.get("url", "")
        derivs = (page.get("videoinfo") or [{}])[0].get("derivatives", [])
        best = None
        for d in derivs:
            h = d.get("height") or 0
            src = (d.get("src") or "").split("?")[0].lower()
            if src.endswith((".webm", ".mp4")) and 360 <= h <= 2160 and (best is None or h > (best.get("height") or 0)):
                best = d
        if best:
            media = best["src"]
        title = page["title"].removeprefix("File:").rsplit(".", 1)[0]
        out.append(Candidate(
            platform="wikimedia", title=title,
            page_url=ii.get("descriptionurl", f"https://commons.wikimedia.org/wiki/{page['title']}"),
            author=strip_html(meta.get("Artist", {}).get("value", ""))[:120],
            media_url=media, thumbnail=ii.get("thumburl", ""),
            description=strip_html(meta.get("ImageDescription", {}).get("value", ""))[:600],
            duration=float(ii["duration"]) if ii.get("duration") else None,
            published=strip_html(meta.get("DateTimeOriginal", {}).get("value", ""))[:20],
            license=lic, license_url=meta.get("LicenseUrl", {}).get("value", ""),
            reuse=FREE, width=ii.get("width"), height=ii.get("height"),
        ))
    return out
