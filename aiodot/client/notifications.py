from typing import Dict, Any, Optional


class NotificationsMixin:
    async def get_notifications(self, page_size: int = 50, cursor: str = None) -> Dict[str, Any]:
        params = {"page_size": page_size}
        if cursor:
            params["cursor"] = cursor
        return await self._get("/notifications/", params=params)

    async def get_notification_preferences(self) -> Dict:
        return await self._get("/notifications/preferences/")

    async def update_notification_preferences(self, **kwargs) -> Dict:
        return await self._patch("/notifications/preferences/", json=kwargs)

    async def mark_all_notifications_read(self) -> bool:
        await self._post("/notifications/read-all/")
        return True

    async def mark_notification_read(self, notification_id: str) -> bool:
        await self._post(f"/notifications/{notification_id}/read/")
        return True

    async def delete_notification(self, notification_id: str) -> bool:
        await self._delete(f"/notifications/{notification_id}/")
        return True

    async def get_notifications_count(self) -> int:
        data = await self._get("/notifications/count/")
        return data.get("count", 0)

    async def accept_follow_request(self, user_id: str) -> bool:
        await self._post("/auth/follow/accept/", json={"user_id": user_id})
        return True

    async def reject_follow_request(self, user_id: str) -> bool:
        await self._post("/auth/follow/reject/", json={"user_id": user_id})
        return True