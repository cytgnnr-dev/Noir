"""Run all selected sources, merge, score, pre-select five."""
from concurrent.futures import ThreadPoolExecutor

from . import scoring
from .config import YOUTUBE_API_KEY, anthropic_available
from .sources import archive, reddit, web, wikimedia, youtube

SOURCES = {
    "web": ("Open web via Claude web search (TikTok, YouTube, Instagram, Reddit, X ...)", lambda: anthropic_available()),
    "youtube": ("YouTube Data API", lambda: bool(YOUTUBE_API_KEY)),
    "reddit": ("Reddit", lambda: True),
    "wikimedia": ("Wikimedia Commons (free licences)", lambda: True),
    "archive": ("Internet Archive", lambda: True),
}


def source_status() -> list[dict]:
    return [{"id": k, "name": v[0], "available": v[1]()} for k, v in SOURCES.items()]


def discover(topic: str, sources: list[str], cc_only: bool = False, use_ai: bool = True, log=print) -> dict:
    tasks = {}
    if "web" in sources and anthropic_available():
        tasks["web"] = lambda: web.search(topic, log=log)
    if "youtube" in sources and YOUTUBE_API_KEY:
        tasks["youtube"] = lambda: youtube.search(topic, cc_only=cc_only)
    if "reddit" in sources and not cc_only:
        tasks["reddit"] = lambda: reddit.search(topic)
    if "wikimedia" in sources:
        tasks["wikimedia"] = lambda: wikimedia.search(topic)
    if "archive" in sources:
        tasks["archive"] = lambda: archive.search(topic)
    if not tasks:
        raise RuntimeError("No usable source selected (check API keys).")
    results, errors = [], {}
    with ThreadPoolExecutor(len(tasks)) as ex:
        futs = {k: ex.submit(f) for k, f in tasks.items()}
        for k, f in futs.items():
            try:
                found = f.result()
                log(f"{k}: {len(found)} clips found")
                results += found
            except Exception as e:
                errors[k] = str(e).splitlines()[0][:200]
                log(f"{k}: failed - {errors[k]}")
    if cc_only:
        results = [c for c in results if c.reuse == "free"]
    log(f"Scoring {len(results)} candidates ...")
    ranked = scoring.score_all(topic, results, use_ai=use_ai, log=log)
    top = scoring.pick_top5(ranked)
    if len(ranked) < 10:
        log(f"Only {len(ranked)} candidates found (goal: at least 10). Try other sources, wording, or add URLs.")
    return {"candidates": [c.to_dict() for c in ranked], "selected": top, "errors": errors}
