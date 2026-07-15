from typing import Dict, Any


class ThreadsMixin:
    async def create_threads(self, post_id: str, threads_data: Dict) -> Dict:
        return await self._post(f"/posts/{post_id}/threads/", json=threads_data)

    async def get_threads(self, post_id: str) -> Dict:
        return await self._get(f"/posts/{post_id}/threads/")

    async def get_threads_view(self, post_id: str) -> Dict:
        return await self._get(f"/posts/{post_id}/threads/view/")

    async def get_thread(self, thread_id: str) -> Dict:
        return await self._get(f"/threads/{thread_id}/")