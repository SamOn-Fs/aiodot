from typing import Dict, Optional
from ..objects import User
from ..utils.validators import validate_profile_visibility


class ProfileMixin:
    async def get_me(self) -> User:
        data = await self._get("/auth/profile/")
        return User.from_dict(data)

    async def update_profile(self, **kwargs) -> User:
        data = await self._patch("/auth/profile/", json=kwargs)
        return User.from_dict(data)

    async def get_profile_visibility(self) -> Dict:
        return await self._get("/auth/profile/visibility/")

    async def set_profile_visibility(self, visibility: str) -> Dict:
        validate_profile_visibility(visibility)
        return await self._patch(
            "/auth/profile/visibility/",
            json={"profile_visibility": visibility}
        )

    async def upload_avatar_request(self, filename: str, content_type: str = "image/gif") -> Dict:
        return await self._post("/auth/profile/avatar/upload/", json={
            "filename": filename,
            "content_type": content_type,
        })

    async def upload_avatar_put(self, upload_url: str, file_path: str, content_type: str = "image/gif") -> bool:
        import os
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        with open(file_path, "rb") as f:
            data = f.read()
        async with self.http.put(upload_url, data=data, headers={"Content-Type": content_type}) as resp:
            return resp.status in (200, 201, 204)

    async def upload_avatar(self, file_path: str, filename: str = "avatar.gif", content_type: str = "image/gif") -> Optional[str]:
        req = await self.upload_avatar_request(filename, content_type)
        upload_url = req.get("upload_url") or req.get("url")
        if not upload_url:
            return None
        ok = await self.upload_avatar_put(upload_url, file_path, content_type)
        return req.get("avatar_key") or req.get("key") if ok else None

    async def upload_header(self, file_path: str, filename: str = "header.jpg", content_type: str = "image/jpeg") -> Optional[str]:
        import os
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        req = await self._post("/auth/profile/header/upload/", json={
            "filename": filename,
            "content_type": content_type,
        })
        upload_url = req.get("upload_url") or req.get("url")
        if not upload_url:
            return None
        with open(file_path, "rb") as f:
            data = f.read()
        async with self.http.put(upload_url, data=data, headers={"Content-Type": content_type}) as resp:
            if resp.status not in (200, 201, 204):
                return None
        return req.get("header_key") or req.get("key")