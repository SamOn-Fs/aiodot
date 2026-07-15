from typing import Dict, Any


class SearchMixin:
    async def search_users(self, query: str) -> Dict:
        return await self._get("/auth/profile/search", params={"q": query})

    async def search_conversations(self, query: str, tab: str = "all", offset: int = 0) -> Dict[str, Any]:
        params = {"q": query, "tab": tab, "offset": offset}
        return await self._get("/chat/search/", params=params)