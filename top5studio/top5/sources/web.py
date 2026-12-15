"""Open-web clip discovery with Claude's web search tool.

Claude searches the web (TikTok, YouTube, Instagram, Reddit, news sites ...) for concrete clip URLs.
Every URL it returns is then opened with yt-dlp: only clips whose page really exists and really
contains a video are kept, so invented links never reach the user."""
import json
import re
from concurrent.futures import ThreadPoolExecutor

import anthropic

from ..config import CLAUDE_MODEL
from . import urlinfo

PROMPT = """Find real, existing short video clips on the public web for a vertical "{topic}" ranking video.

Search TikTok, YouTube (including Shorts), Instagram Reels, Reddit, X and news/sports sites.
I need at least 15 different candidate clips. Rules:
- Every clip must be a specific, individual video page URL that you actually saw in search results
  (e.g. https://www.tiktok.com/@user/video/123..., https://www.youtube.com/watch?v=..., https://www.youtube.com/shorts/...,
  https://www.instagram.com/reel/..., https://www.reddit.com/r/.../comments/...). No channel pages, no search pages,
  no compilation videos that themselves rank several clips unless nothing else exists.
- Never invent or guess URLs or events. If you are not sure a URL exists, leave it out.
- Prefer clips that are popular, surprising and clearly match the topic, and prefer the ORIGINAL upload
  over re-uploads when you can tell.

When done, answer with only a JSON array (no prose) of objects with keys:
"url", "platform", "title" (what happens in the clip, max 12 words), "why" (why it fits, max 15 words),
"original_source" (who filmed/published it originally if known, else "")."""


def _final_text(client, topic: str) -> str:
    messages = [{"role": "user", "content": PROMPT.format(topic=topic)}]
    for _ in range(6):  # pause_turn continuations
        resp = client.beta.messages.create(
            model=CLAUDE_MODEL, max_tokens=16000,
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
            output_config={"effort": "medium"},
            tools=[{"type": "web_search_20260318", "name": "web_search", "max_uses": 12}],
            messages=messages,
        )
        if resp.stop_reason == "refusal":
            raise RuntimeError("Claude declined the web search request")
        if resp.stop_reason == "pause_turn":
            messages = [messages[0], {"role": "assistant", "content": resp.content}]
            continue
        return "".join(b.text for b in resp.content if b.type == "text")
    raise RuntimeError("web search did not finish")


def _parse(text: str) -> list[dict]:
    m = re.search(r"\[.*\]", text, re.S)
    if not m:
        return []
    try:
        items = json.loads(m.group(0))
    except json.JSONDecodeError:
        return []
    return [i for i in items if isinstance(i, dict) and str(i.get("url", "")).startswith("http")]


def search(topic: str, log=print) -> list:
    client = anthropic.Anthropic()
    items = _parse(_final_text(client, topic))
    log(f"Web search proposed {len(items)} URLs - verifying each one ...")
    seen, uniq = set(), []
    for it in items:
        u = it["url"].split("?")[0] if "tiktok.com" in it["url"] or "instagram.com" in it["url"] else it["url"]
        if u not in seen:
            seen.add(u)
            uniq.append((u, it))

    def check(pair):
        url, it = pair
        try:
            c = urlinfo.fetch(url, timeout=20)
        except Exception as e:
            return None, f"{url}: {str(e).splitlines()[0][:120]}"
        c.ai_note = it.get("why", "")
        if it.get("original_source"):
            c.reasons.append(f"Original source (per web search): {it['original_source']}")
        c.reasons.append("Found via web search, verified to exist")
        return c, None

    out = []
    with ThreadPoolExecutor(6) as ex:
        for c, err in ex.map(check, uniq):
            if c:
                out.append(c)
            else:
                log(f"  dropped (could not verify): {err}")
    return out
