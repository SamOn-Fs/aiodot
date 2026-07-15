from typing import Dict


class BookmarksMixin:
    async def get_bookmarks(self, limit: int = 20, cursor: str = None) -> Dict:
        params = {"limit": limit}
        if cursor:
            params["cursor"] = cursor
        return await self._get("/dots/bookmarks/", params=params)