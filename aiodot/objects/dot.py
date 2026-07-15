from __future__ import annotations

from typing import Any, Dict, List, Optional
from dataclasses import dataclass, field


@dataclass
class Dot:
    id: str = ""
    short_id: str = ""
    content: str = ""
    dot_type: str = "dot"
    author: Dict[str, Any] = field(default_factory=dict)
    reply_to: Optional[str] = None
    repost_of: Optional[str] = None
    quote_of: Optional[str] = None
    likes_count: int = 0
    replies_count: int = 0
    reposts_count: int = 0
    quotes_count: int = 0
    bookmarks_count: int = 0
    view_count: int = 0
    stars: int = 0
    is_liked: bool = False
    is_reposted: bool = False
    is_bookmarked: bool = False
    created_at: Optional[str] = None
    edited_at: Optional[str] = None
    media: List[Dict] = field(default_factory=list)
    entities: Dict = field(default_factory=dict)
    sensitive_type: str = "normal"

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Dot":
        vc = data.get("viewer_context", {})
        return cls(
            id=data.get("id", ""),
            short_id=data.get("short_id", ""),
            content=data.get("content", ""),
            dot_type=data.get("dot_type", "dot"),
            author=data.get("author", {}),
            reply_to=data.get("reply_to"),
            repost_of=data.get("repost_of"),
            quote_of=data.get("quote_of"),
            likes_count=data.get("likes_count", 0),
            replies_count=data.get("replies_count", 0),
            reposts_count=data.get("reposts_count", 0),
            quotes_count=data.get("quotes_count", 0),
            bookmarks_count=data.get("bookmarks_count", 0),
            view_count=data.get("view_count", 0),
            stars=data.get("stars", 0),
            is_liked=vc.get("is_liked", False),
            is_reposted=vc.get("is_reposted", False),
            is_bookmarked=vc.get("is_bookmarked", False),
            created_at=data.get("created_at"),
            edited_at=data.get("edited_at"),
            media=data.get("media", []),
            entities=data.get("entities", {}),
            sensitive_type=data.get("sensitive_type", "normal"),
        )

    @property
    def author_username(self) -> str:
        return self.author.get("username", "")

    @property
    def url(self) -> str:
        return f"https://mydot.one/@{self.author_username}/status/{self.short_id}"

    @property
    def is_reply(self) -> bool:
        return self.dot_type == "reply"

    @property
    def is_repost(self) -> bool:
        return self.dot_type == "repost"

    @property
    def is_quote(self) -> bool:
        return self.dot_type == "quote"

    def __repr__(self) -> str:
        return f"Dot(id={self.id}, short_id={self.short_id})"