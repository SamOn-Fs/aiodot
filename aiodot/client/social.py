from typing import Dict


class SocialMixin:
    async def follow(self, user_id: str) -> bool:
        await self._post("/auth/follow/", json={"target_id": user_id})
        return True

    async def unfollow(self, user_id: str) -> bool:
        await self._post("/auth/unfollow/", json={"target_id": user_id})
        return True

    async def block(self, user_id: str) -> bool:
        await self._post("/auth/block/", json={"target_id": user_id})
        return True

    async def unblock(self, user_id: str) -> bool:
        await self._post("/auth/unblock/", json={"target_id": user_id})
        return True

    async def mute(self, user_id: str) -> bool:
        await self._post("/auth/mute/", json={"target_id": user_id})
        return True

    async def unmute(self, user_id: str) -> bool:
        await self._post("/auth/unmute/", json={"target_id": user_id})
        return True

    async def get_user_followers(self, username: str, page_size: int = 20) -> Dict:
        return await self._get(f"/auth/{username}/followers/", params={"page_size": page_size})

    async def get_user_following(self, username: str, page_size: int = 20) -> Dict:
        return await self._get(f"/auth/{username}/following/", params={"page_size": page_size})

    async def search_users(self, query: str) -> Dict:
        return await self._get("/auth/profile/search", params={"q": query})