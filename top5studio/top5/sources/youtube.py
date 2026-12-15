"""YouTube Data API v3 search (needs YOUTUBE_API_KEY). Official API, no scraping."""
import re

from ..config import YOUTUBE_API_KEY
from ..models import Candidate, FREE, PERMISSION
from .common import get_json, search_query

API = "https://www.googleapis.com/youtube/v3"


def _iso_duration(s: str) -> float:
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    if not m:
        return 0.0
    d, h, mi, se = (int(x or 0) for x in m.groups())
    return float(d * 86400 + h * 3600 + mi * 60 + se)


def search(topic: str, limit: int = 25, cc_only: bool = False) -> list[Candidate]:
    if not YOUTUBE_API_KEY:
        raise RuntimeError("YOUTUBE_API_KEY not set")
    q = search_query(topic)
    ids: list[str] = []
    # two passes: short clips (best for compilations) and most viewed overall
    passes = [{"videoDuration": "short", "order": "relevance"}, {"order": "viewCount"}]
    for p in passes:
        params = {"part": "id", "q": q, "type": "video", "maxResults": min(limit, 50),
                  "key": YOUTUBE_API_KEY, "safeSearch": "moderate", **p}
        if cc_only:
            params["videoLicense"] = "creativeCommon"
        for it in get_json(f"{API}/search", params=params).get("items", []):
            vid = it["id"].get("videoId")
            if vid and vid not in ids:
                ids.append(vid)
    out: list[Candidate] = []
    for i in range(0, len(ids), 50):
        data = get_json(f"{API}/videos", params={
            "part": "snippet,contentDetails,statistics,status", "id": ",".join(ids[i:i + 50]),
            "key": YOUTUBE_API_KEY})
        for v in data.get("items", []):
            sn, st, cd = v["snippet"], v.get("statistics", {}), v["contentDetails"]
            cc = v.get("status", {}).get("license") == "creativeCommon"
            thumbs = sn.get("thumbnails", {})
            thumb = (thumbs.get("high") or thumbs.get("medium") or thumbs.get("default") or {}).get("url", "")
            out.append(Candidate(
                platform="youtube", title=sn.get("title", ""),
                page_url=f"https://www.youtube.com/watch?v={v['id']}",
                author=sn.get("channelTitle", ""),
                author_url=f"https://www.youtube.com/channel/{sn.get('channelId', '')}",
                thumbnail=thumb, description=sn.get("description", "")[:600],
                duration=_iso_duration(cd.get("duration", "")),
                views=int(st["viewCount"]) if "viewCount" in st else None,
                likes=int(st["likeCount"]) if "likeCount" in st else None,
                comments=int(st["commentCount"]) if "commentCount" in st else None,
                published=sn.get("publishedAt", "")[:10],
                license="CC BY 3.0 (YouTube Creative Commons)" if cc else "Standard YouTube License",
                license_url="https://creativecommons.org/licenses/by/3.0/legalcode" if cc else "https://www.youtube.com/static?template=terms",
                reuse=FREE if cc else PERMISSION,
            ))
    return out
