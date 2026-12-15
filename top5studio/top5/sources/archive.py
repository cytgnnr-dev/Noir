"""Internet Archive (archive.org) movies collection. Items with a CC/PD licence URL are reusable."""
from ..models import Candidate, FREE, PERMISSION
from .common import get_json, search_query

FREE_MARKERS = ("creativecommons.org", "publicdomain")


def search(topic: str, limit: int = 30) -> list[Candidate]:
    q = search_query(topic)
    data = get_json("https://archive.org/advancedsearch.php", params={
        "q": f"({q}) AND mediatype:movies", "fl[]": ["identifier", "title", "creator", "licenseurl",
                                                      "downloads", "description", "date"],
        "sort[]": "downloads desc", "rows": limit, "output": "json"})
    out = []
    for d in data.get("response", {}).get("docs", []):
        lic = d.get("licenseurl") or ""
        free = any(m in lic for m in FREE_MARKERS)
        desc = d.get("description") or ""
        if isinstance(desc, list):
            desc = " ".join(desc)
        creator = d.get("creator") or ""
        if isinstance(creator, list):
            creator = ", ".join(creator)
        ident = d["identifier"]
        out.append(Candidate(
            platform="archive", title=str(d.get("title", ident)),
            page_url=f"https://archive.org/details/{ident}", author=creator,
            thumbnail=f"https://archive.org/services/img/{ident}", description=str(desc)[:600],
            views=d.get("downloads"), published=str(d.get("date", ""))[:10],
            license=lic.replace("https://", "").replace("http://", "") if lic else "No licence stated",
            license_url=lic, reuse=FREE if free else PERMISSION,
        ))
    return out


def resolve_media(ident: str) -> str:
    """Pick the best mp4 file of an archive.org item."""
    meta = get_json(f"https://archive.org/metadata/{ident}")
    files = [f for f in meta.get("files", []) if f.get("name", "").lower().endswith(".mp4")]
    if not files:
        raise RuntimeError("no mp4 file in this archive.org item")
    files.sort(key=lambda f: int(f.get("size", 0) or 0))
    # largest file below ~400 MB
    pick = [f for f in files if int(f.get("size", 0) or 0) < 400e6] or files[:1]
    return f"https://archive.org/download/{ident}/{pick[-1]['name']}"
