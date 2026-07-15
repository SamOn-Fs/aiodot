from typing import Dict


class FeedMixin:
    async def home_feed(self, page_size: int = 40) -> Dict:
        return await self._get("/feed/suggestions/timeline/", params={"page_size": page_size})

    async def following_feed(self, **params) -> Dict:
        return await self._get("/feed/following/", params=params)

    async def explore_users_suggestions(self, limit: int = 20, cursor: str = None) -> Dict:
        p = {"limit": limit}
        if cursor:
            p["cursor"] = cursor
        return await self._get("/feed/suggestions/follow/", params=p)

    async def get_topic_dots(self, topic_id: str, limit: int = 20, cursor: str = None) -> Dict:
        p = {"limit": limit}
        if cursor:
            p["cursor"] = cursor
        return await self._get(f"/topics/{topic_id}/dots/", params=p)