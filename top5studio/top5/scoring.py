"""Rank candidates: topic relevance, engagement, clip length and (optionally) Claude's judgement."""
import difflib
import json
import math
import re

from .config import CLAUDE_MODEL, anthropic_available
from .models import Candidate, FREE
from .sources.common import keywords

SYNONYMS = {
    "knockout": ["ko", "knocked out", "knock out", "kos", "one punch", "faceplant"],
    "knockouts": ["ko", "knocked out", "knock out", "kos", "one punch"],
    "karma": ["instant karma", "got what", "deserved", "payback", "instant regret"],
    "fail": ["fails", "fail", "wcgw", "what could go wrong", "oops"],
    "fails": ["fail", "wcgw", "what could go wrong", "oops"],
    "goal": ["goals", "golazo", "scores", "strike", "volley", "bicycle kick", "free kick", "gol", "golü", "golazo", "tor", "but"],
    "goals": ["goal", "golazo", "scores", "strike", "volley", "bicycle kick", "free kick", "gol", "golü", "golazo", "tor", "but"],
    "football": ["soccer", "goal", "league", "lig", "liga", "futbol", "fußball", "calcio", "world cup", "fifa", "fc"],
    "soccer": ["football", "goal", "league", "lig", "liga", "futbol", "world cup", "fifa", "fc"],
    "funniest": ["funny", "hilarious", "lol", "laugh"],
    "craziest": ["crazy", "insane", "wild", "unbelievable"],
    "insane": ["crazy", "insane", "wild", "unbelievable"],
}


# words that usually mean "not the moment itself" (talk, compilation, reaction ...)
NEGATIVE = ["interview", "press conference", "podcast", "reaction", "reacts", "trailer", "tutorial", "how to",
            "explained", "analysis", "vlog", "livestream", "full match", "full game", "documentary", "news",
            "인터뷰", "기자회견", "röportaj", "basın toplantısı"]


def negative_hits(c: Candidate) -> list[str]:
    text = f"{c.title} {c.description[:200]}".lower()
    return [n for n in NEGATIVE if n in text]


def _stem(w: str) -> str:
    for suf in ("ing", "es", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[: -len(suf)]
    return w


# hype adjectives say little about whether footage matches -> low weight
ADJ = {"craziest", "crazy", "insane", "funniest", "funny", "best", "wildest", "wild", "amazing", "epic", "biggest",
       "greatest", "worst", "unbelievable", "incredible", "scariest", "most", "brutal", "savage", "legendary", "iconic"}


def relevance(c: Candidate, kws: list[str]) -> float:
    if not kws:
        return 50.0
    text = f" {c.title} {c.description} ".lower()
    hits = total = 0.0
    for k in kws:
        w = 0.3 if k in ADJ else 1.0
        total += w
        if _stem(k) in text:
            hits += w
        elif any(re.search(r"\b" + re.escape(s) + r"\b", text) for s in SYNONYMS.get(k, [])):
            hits += 0.8 * w
    return 100.0 * hits / total


def engagement(c: Candidate) -> float:
    if c.views:
        return max(0.0, min(100.0, (math.log10(c.views + 1) - 3) * 20))       # 1k -> 0, 100M -> 100
    if c.likes:
        return max(0.0, min(100.0, (math.log10(c.likes + 1) - 1) * 25))       # 10 -> 0, 100k -> 100
    return 25.0


def length_fit(c: Candidate) -> float:
    d = c.duration
    if d is None:
        return 50.0
    if d < 3:
        return 10.0
    if d <= 90:
        return 100.0
    if d <= 300:
        return 60.0
    return 25.0


def _norm_title(t: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", t.lower())


def dedupe(cands: list[Candidate]) -> list[Candidate]:
    """Remove the same URL twice and mark likely re-uploads (near identical titles)."""
    out: list[Candidate] = []
    for c in sorted(cands, key=lambda x: x.engagement, reverse=True):
        if any(c.page_url == o.page_url for o in out):
            continue
        for o in out:
            if len(c.title) > 12 and difflib.SequenceMatcher(None, _norm_title(c.title), _norm_title(o.title)).ratio() > 0.85:
                c.reasons.append(f"Possible re-upload of: {o.title[:60]} ({o.platform})")
                c.score -= 15
                break
        out.append(c)
    return out


AI_SCHEMA = {
    "type": "object",
    "properties": {"clips": {"type": "array", "items": {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "matches_topic": {"type": "boolean"},
            "entertainment": {"type": "integer"},
            "label": {"type": "string"},
            "caption": {"type": "string"},
            "reason": {"type": "string"},
        },
        "required": ["id", "matches_topic", "entertainment", "label", "caption", "reason"],
        "additionalProperties": False}}},
    "required": ["clips"], "additionalProperties": False,
}

AI_PROMPT = """You are the researcher for a vertical "{topic}" ranking video (TikTok/Shorts/Reels).
Below are real clips found online, as JSON metadata (title, description, platform, stats, duration).
You cannot see the videos, only this metadata. For every clip decide:
- matches_topic: does the metadata clearly indicate the footage shows what the topic asks for?
  (compilations, reaction videos, podcasts, tutorials, trailers, games/animations and unrelated clips -> false)
- entertainment: 1-10, how surprising / funny / impressive the moment likely is for a short-form audience.
- label: 2-4 word ranking label as shown next to the number in the list (e.g. "went flying", "bicycle kick"),
  lowercase, no emojis, no hashtags.
- caption: one short voiceover sentence (max 14 words) describing the clip, using ONLY facts from the metadata.
  Never invent names, places, results or events that are not in the metadata.
- reason: max 15 words, why you rated it like that.

Clips:
{clips}"""


def ai_review(topic: str, cands: list[Candidate], log=print) -> bool:
    if not anthropic_available() or not cands:
        return False
    import anthropic
    client = anthropic.Anthropic()
    payload = [{"id": c.id, "platform": c.platform, "title": c.title, "description": c.description[:300],
                "views": c.views, "likes": c.likes, "duration_s": c.duration, "author": c.author}
               for c in cands[:60]]
    try:
        resp = client.beta.messages.create(
            model=CLAUDE_MODEL, max_tokens=16000,
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
            output_config={"effort": "low", "format": {"type": "json_schema", "schema": AI_SCHEMA}},
            messages=[{"role": "user", "content": AI_PROMPT.format(topic=topic, clips=json.dumps(payload, ensure_ascii=False))}],
        )
    except Exception as e:
        log(f"AI review skipped: {e}")
        return False
    if resp.stop_reason in ("refusal", "max_tokens"):
        log(f"AI review skipped (stop_reason={resp.stop_reason})")
        return False
    text = "".join(b.text for b in resp.content if b.type == "text")
    by_id = {c.id: c for c in cands}
    for r in json.loads(text).get("clips", []):
        c = by_id.get(r["id"])
        if not c:
            continue
        c.matches_topic = bool(r["matches_topic"])
        c.ai_note = (c.ai_note + " | " if c.ai_note else "") + f"AI {r['entertainment']}/10: {r['reason']}"
        c.label = r["label"][:28]
        c.caption = r["caption"]
        c._ent = max(1, min(10, int(r["entertainment"])))  # type: ignore[attr-defined]
    return True


def default_label(c: Candidate, kws: list[str]) -> str:
    t = re.sub(r"#\S+|@\S+|https?://\S+|\[.*?\]|\(.*?\)", " ", c.title)
    t = re.sub(r"[^\w' ]", " ", t)
    words = [w for w in t.split() if w.lower() not in ("top", "5", "best", "the", "of", "compilation", "video")]
    return " ".join(words[:3]).lower()


def score_all(topic: str, cands: list[Candidate], use_ai: bool = True, log=print) -> list[Candidate]:
    kws = keywords(topic)
    for c in cands:
        c.relevance = round(relevance(c, kws), 1)
        c.engagement = round(engagement(c), 1)
    cands = dedupe(cands)
    ai = use_ai and ai_review(topic, cands, log)
    for c in cands:
        fit = length_fit(c)
        if ai and hasattr(c, "_ent"):
            base = 0.45 * c._ent * 10 + 0.2 * c.relevance + 0.25 * c.engagement + 0.1 * fit
            if c.matches_topic is False:
                base -= 40
        else:
            base = 0.5 * c.relevance + 0.35 * c.engagement + 0.15 * fit
            c.matches_topic = c.relevance >= 40 if c.matches_topic is None else c.matches_topic
        neg = negative_hits(c)
        if neg:
            base -= 25
            c.reasons.append("Probably not the moment itself: " + ", ".join(neg[:3]))
            if not ai:
                c.matches_topic = False
        if c.reuse == FREE:
            base += 3
        c.score = round(max(0.0, min(100.0, base + c.score)), 1)
        if not c.label:
            c.label = default_label(c, kws)
        c.reasons.append(f"relevance {c.relevance:.0f} · engagement {c.engagement:.0f} · length fit {fit:.0f}")
        if hasattr(c, "_ent"):
            del c._ent
    return sorted(cands, key=lambda c: c.score, reverse=True)


def pick_top5(cands: list[Candidate]) -> list[str]:
    good = [c for c in cands if c.matches_topic is not False and (c.duration is None or c.duration >= 3)]
    return [c.id for c in good[:5]]
