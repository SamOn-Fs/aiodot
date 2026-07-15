from typing import Dict, Any


class TrendingMixin:
    async def get_trending_hashtags(self) -> Any:
        return await self._get("/dots/hashtags/trending/")

    async def get_trending_media(self, limit: int = 24) -> Dict:
        return await self._get("/dots/media/trending/", params={"limit": limit})

    async def explore_media_trending(self, limit: int = 24, media_type: str = "all") -> Dict:
        params = {"limit": limit}
        if media_type != "all":
            params["media_type"] = media_type
        data = await self._get("/dots/media/trending/", params=params)
        return data.get("results", []) if isinstance(data, dict) else data

    async def explore_hashtag_trending(self, limit: int = 20) -> Dict:
        params = {"limit": limit}
        data = await self._get("/dots/hashtags/trending/", params=params)
        return data.get("results", []) if isinstance(data, dict) else data