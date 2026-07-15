from typing import Dict, List, Optional, Any
from ..objects import Dot


class DotsMixin:
    async def get_dot(self, dot_id: str) -> Dot:
        return Dot.from_dict(await self._get(f"/dots/{dot_id}/"))

    async def get_dot_likes(self, dot_id: str) -> Any:
        return await self._get(f"/dots/{dot_id}/likes/")

    async def get_user_dots(self, user_id: str, dot_type: str = "dot,quote,repost", limit: int = 20) -> Dict:
        return await self._get(f"/dots/user/{user_id}/", params={"dot_type": dot_type, "limit": limit})

    async def get_user_replies(self, user_id: str) -> Dict:
        return await self._get(f"/dots/user/{user_id}/", params={"dot_type": "reply"})

    async def get_user_likes(self, user_id: str) -> Dict:
        return await self._get(f"/dots/user/{user_id}/activity/", params={"action_type": "like"})

    async def get_replies(self, dot_id: str, page: int = 1, limit: int = 20) -> Dict:
        return await self._get(f"/dots/{dot_id}/replies/", params={"page": page, "limit": limit})

    async def get_reposts(self, dot_id: str) -> Dict:
        return await self._get(f"/dots/{dot_id}/reposts/")

    async def get_quotes(self, dot_id: str) -> Dict:
        return await self._get(f"/dots/{dot_id}/quotes/")

    async def get_repost_users(self, dot_id: str, limit: int = 20, cursor: str = None) -> Dict[str, Any]:
        params = {"limit": limit}
        if cursor:
            params["cursor"] = cursor
        return await self._get(f"/posts/{dot_id}/reposts/", params=params)

    async def get_quote_users(self, dot_id: str, limit: int = 20, cursor: str = None) -> Dict[str, Any]:
        params = {"limit": limit}
        if cursor:
            params["cursor"] = cursor
        return await self._get(f"/posts/{dot_id}/quotes/", params=params)

    async def get_reposts_and_quotes(self, dot_id: str, limit: int = 20) -> Dict[str, Any]:
        import asyncio
        reposts, quotes = await asyncio.gather(
            self.get_repost_users(dot_id, limit=limit),
            self.get_quote_users(dot_id, limit=limit)
        )
        return {
            "reposts": reposts.get("results", []),
            "quotes": quotes.get("results", []),
            "reposts_cursor": reposts.get("next"),
            "quotes_cursor": quotes.get("next")
        }

    async def create_dot(
        self,
        content: str,
        dot_type: str = "dot",
        reply_to: str = None,
        repost_of: str = None,
        quote_of: str = None,
        media_ids: List[str] = None,
        reply_permission: str = "everyone"
    ) -> Dot:
        body = {k: v for k, v in {
            "dot_type": dot_type,
            "content": content,
            "reply_to": reply_to,
            "repost_of": repost_of,
            "quote_of": quote_of,
            "media_ids": media_ids or [],
            "reply_permission": reply_permission,
        }.items() if v is not None}
        return Dot.from_dict(await self._post("/dots/", json=body))

    async def reply(self, dot_id: str, content: str, media_ids: List[str] = None, reply_permission: str = "everyone") -> Dot:
        return await self.create_dot(content=content, dot_type="reply", reply_to=dot_id, media_ids=media_ids, reply_permission=reply_permission)

    async def repost(self, dot_id: str, media_ids: List[str] = None) -> Dot:
        return await self.create_dot(content="", dot_type="repost", repost_of=dot_id, media_ids=media_ids)

    async def quote(self, dot_id: str, content: str, media_ids: List[str] = None, reply_permission: str = "everyone") -> Dot:
        return await self.create_dot(content=content, dot_type="quote", quote_of=dot_id, media_ids=media_ids, reply_permission=reply_permission)

    async def like(self, dot_id: str) -> bool:
        await self._post(f"/dots/{dot_id}/like/")
        return True

    async def unlike(self, dot_id: str) -> bool:
        await self._delete(f"/dots/{dot_id}/like/")
        return True

    async def bookmark(self, dot_id: str) -> bool:
        await self._post(f"/dots/{dot_id}/bookmark/")
        return True

    async def unbookmark(self, dot_id: str) -> bool:
        await self._delete(f"/dots/{dot_id}/bookmark/")
        return True

    async def edit_dot(self, dot_id: str, content: str) -> Dot:
        return Dot.from_dict(await self._patch(f"/dots/{dot_id}/", json={"content": content}))

    async def delete_dot(self, dot_id: str) -> bool:
        await self._delete(f"/dots/{dot_id}/")
        return True

    async def undo_repost(self, dot_id: str) -> bool:
        await self._delete(f"/posts/{dot_id}/unrepost/")
        return True

    async def set_reply_permission(self, dot_id: str, permission: str) -> bool:
        valid = {"everyone", "following", "mentioned", "nobody"}
        if permission not in valid:
            raise ValueError(f"permission must be one of {valid}")
        await self._patch(f"/posts/{dot_id}/permissions/", json={"reply_permission": permission})
        return True