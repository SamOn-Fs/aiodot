from __future__ import annotations

from typing import Any, Dict, List, Optional
from dataclasses import dataclass, field

from .dot import Dot


@dataclass
class Thread:
    id: str = ""
    root_dot_id: str = ""
    dots: List[Dict] = field(default_factory=list)
    created_at: str = ""
    updated_at: str = ""

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Thread":
        return cls(
            id=data.get("id", ""),
            root_dot_id=data.get("root_dot_id", data.get("post_id", "")),
            dots=data.get("dots", []),
            created_at=data.get("created_at", ""),
            updated_at=data.get("updated_at", ""),
        )


@dataclass
class ThreadView:
    thread: Optional[Thread] = None
    replies: List[Dot] = field(default_factory=list)
    all_dots: List[Dot] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ThreadView":
        return cls(
            thread=Thread.from_dict(data.get("thread", {})),
            replies=[Dot.from_dict(d) for d in data.get("replies", [])],
            all_dots=[Dot.from_dict(d) for d in data.get("all_dots", [])],
        )