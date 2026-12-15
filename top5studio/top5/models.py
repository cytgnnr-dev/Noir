"""Candidate clip data model shared by all sources."""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field, asdict
from typing import Optional

# reuse values
FREE = "free"                    # licence allows reuse (CC / public domain) with attribution
PERMISSION = "permission"        # all rights reserved / unknown -> needs the rights holder's OK
OWN = "own"                      # user-provided file, user states they hold the rights


@dataclass
class Candidate:
    platform: str                 # youtube | reddit | wikimedia | archive | tiktok | instagram | web | upload
    title: str
    page_url: str                 # where a human can watch the original
    author: str = ""
    author_url: str = ""
    original_url: str = ""        # original source if the post is a re-upload/link (e.g. reddit -> youtube)
    media_url: str = ""           # direct file URL if the source offers one (Commons, Archive)
    thumbnail: str = ""
    description: str = ""
    duration: Optional[float] = None
    views: Optional[int] = None
    likes: Optional[int] = None
    comments: Optional[int] = None
    published: str = ""
    license: str = "Unknown"
    license_url: str = ""
    reuse: str = PERMISSION
    width: Optional[int] = None
    height: Optional[int] = None
    # filled by scoring
    relevance: float = 0.0
    engagement: float = 0.0
    score: float = 0.0
    matches_topic: Optional[bool] = None
    reasons: list = field(default_factory=list)
    ai_note: str = ""
    label: str = ""               # short ranking label shown in the list ("went flying")
    caption: str = ""             # voiceover line for this clip
    local_path: str = ""          # for uploads
    id: str = ""

    def __post_init__(self):
        if not self.id:
            self.id = hashlib.sha1(f"{self.platform}:{self.page_url}".encode()).hexdigest()[:12]

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> "Candidate":
        known = {f for f in cls.__dataclass_fields__}
        return cls(**{k: v for k, v in d.items() if k in known})
