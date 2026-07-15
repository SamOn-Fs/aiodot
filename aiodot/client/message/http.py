from typing import Dict, Any, Optional, List
from ...objects import Conversation, ChatMessage
from ...utils.validators import validate_limit


class MessageHttpMixin:
    async def get_conversations(self, tab: str = "all", offset: int = 0, limit: int = 20) -> Dict[str, Any]:
        params = {"tab": tab, "offset": offset, "limit": limit}
        return await self._get("/chat/conversations/", params=params)

    async def get_conversation(self, conversation_id: str) -> Dict[str, Any]:
        return await self._get(f"/chat/conversations/{conversation_id}/")

    async def get_conversation_summaries(self, tab: str = "all", offset: int = 0, limit: int = 20, q: str = None) -> Dict[str, Any]:
        params = {"tab": tab, "offset": offset, "limit": limit}
        if q:
            params["q"] = q
        return await self._get("/chat/summaries/", params=params)

    async def send_message(self, conversation_id: str, content: str) -> Dict[str, Any]:
        return await self._post(f"/chat/conversations/{conversation_id}/messages/", json={"content": content})

    async def get_messages(self, conversation_id: str, offset: int = 0, limit: int = 50) -> Dict[str, Any]:
        params = {"offset": offset, "limit": limit}
        return await self._get(f"/chat/conversations/{conversation_id}/messages/", params=params)

    async def mark_conversation_read(self, conversation_id: str) -> bool:
        await self._post(f"/chat/conversations/{conversation_id}/read/")
        return True

    async def get_unread_count(self) -> int:
        data = await self._get("/chat/unread-count/")
        return data.get("count", 0)

    async def get_connection_status(self) -> Dict[str, Any]:
        return await self._get("/chat/connection-status/")

    async def search_conversations(self, query: str, tab: str = "all", offset: int = 0) -> Dict[str, Any]:
        params = {"q": query, "tab": tab, "offset": offset}
        return await self._get("/chat/search/", params=params)

    async def init_chat(self) -> Dict[str, Any]:
        return await self._post("/chat/init/")

    async def clear_conversation_selection(self) -> bool:
        await self._post("/chat/clear-selection/")
        return True