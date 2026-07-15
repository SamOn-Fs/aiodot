from typing import Dict, List, Any, Optional


class DonationsMixin:
    async def post_donate(self, to_user: str, value: int, post: str = None) -> Dict[str, Any]:
        body = {"to_user": to_user, "value": value}
        if post:
            body["post"] = post
        return await self._post("/reward/donate/", json=body)

    async def get_donators(self, post_id: str, limit: int = 20, cursor: str = None) -> Dict[str, Any]:
        params = {"limit": limit}
        if cursor:
            params["cursor"] = cursor
        return await self._get(f"/posts/{post_id}/donators/", params=params)

    async def get_great_donators(self, limit: int = 20) -> List[Dict[str, Any]]:
        params = {"limit": limit}
        data = await self._get("/reward/most-donators/", params=params)
        return data.get("results", []) if isinstance(data, dict) else data

    async def get_default_donate_amounts(self) -> List[Dict[str, Any]]:
        data = await self._get("/reward/default-donate-amounts/")
        return data.get("results", []) if isinstance(data, dict) else data