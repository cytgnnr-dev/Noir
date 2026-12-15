import re
import time

import requests

from ..config import USER_AGENT, HTTP_TIMEOUT

STOP = {"top", "5", "five", "the", "of", "a", "an", "most", "best", "ever", "moments", "moment",
        "and", "in", "on", "to", "for", "all", "time", "video", "videos", "clips", "clip", "with"}

session = requests.Session()
session.headers["User-Agent"] = USER_AGENT


def get_json(url: str, retries: int = 3, **kw):
    """GET JSON with polite retry on HTTP 429/503 (honours Retry-After)."""
    for attempt in range(retries + 1):
        r = session.get(url, timeout=HTTP_TIMEOUT, **kw)
        if r.status_code in (429, 503) and attempt < retries:
            try:
                wait = float(r.headers.get("Retry-After", ""))
            except ValueError:
                wait = 0
            time.sleep(min(30.0, wait or 3 * (attempt + 1)))
            continue
        r.raise_for_status()
        return r.json()


def search_query(topic: str) -> str:
    """'Top 5 Craziest Knockouts' -> 'craziest knockouts'."""
    t = re.sub(r"(?i)\btop\s*(5|five|10|ten)\b", " ", topic)
    t = re.sub(r"[#|:]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def keywords(topic: str) -> list[str]:
    words = re.findall(r"[a-zA-Z0-9']+", search_query(topic).lower())
    return [w for w in words if w not in STOP and len(w) > 1]


def strip_html(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()
