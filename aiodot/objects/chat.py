from __future__ import annotations

from typing import Any, Dict, List, Optional
from dataclasses import dataclass, field


@dataclass
class ChatMessage:
    id: str = ""
    content: str = ""
    conversation_id: str = ""
    sender_id: str = ""
    sender: Dict[str, Any] = field(default_factory=dict)
    created_at: str = ""
    is_read: bool = False
    is_own: bool = False

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ChatMessage":
        return cls(
            id=data.get("id", ""),
            content=data.get("content", ""),
            conversation_id=data.get("conversation_id", ""),
            sender_id=data.get("sender_id", ""),
            sender=data.get("sender", {}),
            created_at=data.get("created_at", ""),
            is_read=data.get("is_read", False),
            is_own=data.get("is_own", False),
        )


@dataclass
class Conversation:
    id: str = ""
    name: str = ""
    type: str = "direct"
    participants: List[Dict[str, Any]] = field(default_factory=list)
    last_message: Optional[ChatMessage] = None
    unread_count: int = 0
    is_blocked: bool = False
    created_at: str = ""
    updated_at: str = ""

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Conversation":
        last = ChatMessage.from_dict(data["last_message"]) if data.get("last_message") else None
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            type=data.get("type", "direct"),
            participants=data.get("participants", []),
            last_message=last,
            unread_count=data.get("unread_count", 0),
            is_blocked=data.get("is_blocked", False),
            created_at=data.get("created_at", ""),
            updated_at=data.get("updated_at", ""),
        )