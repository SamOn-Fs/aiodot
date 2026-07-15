from __future__ import annotations

from typing import Any, Dict, Optional

from .dot import Dot


class Notification:
    def __init__(
        self,
        id: str = "",
        type: str = "",
        created_at: str = "",
        is_read: bool = False,
        actor: Optional[Dict] = None,
        dot: Optional[Dot] = None,
    ):
        self.id = id
        self.type = type
        self.created_at = created_at
        self.is_read = is_read
        self.actor = actor
        self.dot = dot

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Notification":
        dot = Dot.from_dict(data["dot"]) if data.get("dot") else None
        return cls(
            id=data.get("id", ""),
            type=data.get("type", ""),
            created_at=data.get("created_at", ""),
            is_read=data.get("is_read", False),
            actor=data.get("actor"),
            dot=dot,
        )

    def __repr__(self) -> str:
        return f"Notification(id={self.id}, type={self.type})"