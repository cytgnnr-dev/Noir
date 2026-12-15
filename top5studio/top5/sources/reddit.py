"""Reddit search. Uses the official OAuth API when REDDIT_CLIENT_ID/SECRET are set,
otherwise the public .json endpoints (which Reddit may rate-limit or block)."""
import time

from ..config import REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET
from ..models import Candidate, PERMISSION
from .common import session, search_query, keywords, HTTP_TIMEOUT

# subreddits that are known to collect the example topics; searched in addition to site-wide search
TOPIC_SUBS = {
    "knockout": ["fightporn", "MMA", "Boxing", "StreetMartialArts"],
    "ko": ["fightporn", "MMA", "Boxing"],
    "karma": ["InstantKarma", "instant_regret", "WinStupidPrizes"],
    "fail": ["Whatcouldgowrong", "WinStupidPrizes", "instant_regret", "funny"],
    "fails": ["Whatcouldgowrong", "WinStupidPrizes", "instant_regret", "funny"],
    "goal": ["soccer", "footballhighlights", "sports"],
    "goals": ["soccer", "footballhighlights", "sports"],
    "football": ["soccer", "footballhighlights"],
    "street": ["PublicFreakout", "CrazyFuckingVideos", "StreetMartialArts"],
    "funny": ["funny", "Unexpected", "ContagiousLaughter"],
    "satisfying": ["oddlysatisfying"],
    "save": ["nextfuckinglevel", "HumansBeingBros"],
    "skill": ["nextfuckinglevel", "BeAmazed"],
}

VIDEO_DOMAINS = ("v.redd.it", "youtube.com", "youtu.be", "streamable.com", "tiktok.com",
                 "instagram.com", "twitter.com", "x.com", "gfycat.com", "clips.twitch.tv")

_token = {"value": "", "exp": 0.0}


def _auth_headers() -> dict:
    if not (REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET):
        return {}
    if time.time() > _token["exp"] - 60:
        r = session.post("https://www.reddit.com/api/v1/access_token",
                         auth=(REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET),
                         data={"grant_type": "client_credentials"}, timeout=HTTP_TIMEOUT)
        r.raise_for_status()
        j = r.json()
        _token.update(value=j["access_token"], exp=time.time() + j.get("expires_in", 3600))
    return {"Authorization": f"bearer {_token['value']}"}


def _get(path: str, params: dict) -> dict:
    h = _auth_headers()
    base = "https://oauth.reddit.com" if h else "https://www.reddit.com"
    url = f"{base}{path}" if h else f"{base}{path}.json"
    r = session.get(url, params={**params, "raw_json": 1}, headers=h, timeout=HTTP_TIMEOUT)
    r.raise_for_status()
    return r.json()


def _to_candidate(p: dict) -> Candidate | None:
    url = p.get("url_overridden_by_dest") or p.get("url") or ""
    domain = p.get("domain", "")
    is_vid = p.get("is_video") or any(d in domain for d in VIDEO_DOMAINS)
    if not is_vid or p.get("over_18"):
        return None
    media = (p.get("secure_media") or p.get("media") or {}) or {}
    rv = media.get("reddit_video") or {}
    oembed = media.get("oembed") or {}
    thumb = ""
    try:
        thumb = p["preview"]["images"][0]["source"]["url"]
    except (KeyError, IndexError, TypeError):
        t = p.get("thumbnail", "")
        thumb = t if t.startswith("http") else ""
    permalink = "https://www.reddit.com" + p.get("permalink", "")
    original = "" if "v.redd.it" in domain or "reddit.com" in domain else url
    author = oembed.get("author_name") or ""
    note = []
    if original:
        note.append(f"Reddit post links to original on {domain}")
    else:
        note.append("Uploaded to Reddit by u/%s - uploader is not necessarily the creator" % p.get("author", "?"))
    c = Candidate(
        platform="reddit", title=p.get("title", ""), page_url=permalink,
        author=author or f"u/{p.get('author', '')}",
        author_url=oembed.get("author_url") or f"https://www.reddit.com/user/{p.get('author', '')}",
        original_url=original, thumbnail=thumb,
        description=f"r/{p.get('subreddit', '')} · {p.get('num_comments', 0)} comments",
        duration=rv.get("duration"), views=None, likes=p.get("score"), comments=p.get("num_comments"),
        published=time.strftime("%Y-%m-%d", time.gmtime(p.get("created_utc", 0))),
        license="All rights reserved (unknown owner)", reuse=PERMISSION,
        width=rv.get("width"), height=rv.get("height"),
    )
    c.reasons = note
    return c


def search(topic: str, limit: int = 40) -> list[Candidate]:
    q = search_query(topic)
    subs: list[str] = []
    for k in keywords(topic):
        subs += [s for s in TOPIC_SUBS.get(k, []) if s not in subs]
    out: dict[str, Candidate] = {}
    errors = []
    queries = [("/search", {"q": q, "sort": "top", "t": "all", "limit": 100, "type": "link"})]
    for s in subs[:4]:
        queries.append((f"/r/{s}/search", {"q": q if len(keywords(topic)) > 1 else "", "restrict_sr": 1,
                                             "sort": "top", "t": "all", "limit": 50}))
        queries.append((f"/r/{s}/top", {"t": "year", "limit": 50}))
    for path, params in queries:
        try:
            data = _get(path, params)
        except Exception as e:  # keep going with other queries
            errors.append(f"{path}: {e}")
            continue
        for ch in data.get("data", {}).get("children", []):
            c = _to_candidate(ch.get("data", {}))
            if c and c.id not in out:
                out[c.id] = c
        time.sleep(0.5)  # be polite
    if not out and errors:
        raise RuntimeError("; ".join(errors[:2]))
    return sorted(out.values(), key=lambda c: c.likes or 0, reverse=True)[:limit]
