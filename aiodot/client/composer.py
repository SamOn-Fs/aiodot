from typing import Dict, List, Any


class ComposerMixin:
    async def get_composer_state(self) -> Dict:
        return await self._get("/composer/state/")

    async def reset_composer(self) -> bool:
        await self._post("/composer/reset/")
        return True

    async def add_thread(self, content: str = "", media_ids: List[str] = None) -> Dict:
        body = {"content": content}
        if media_ids:
            body["media_ids"] = media_ids
        return await self._post("/composer/thread/", json=body)

    async def remove_thread(self, index: int) -> bool:
        await self._delete(f"/composer/thread/{index}/")
        return True