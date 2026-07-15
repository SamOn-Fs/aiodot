import aiohttp
from typing import Optional, Dict, Any
from ..auth import MyDotAuth
from ..wallet import WalletManager


class MyDotClientBase:
    BASE_URL = "https://api.mydot.one/mydot/api/v1"
    TIMEOUT = 30
    USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

    def __init__(
        self,
        token: Optional[str] = None,
        session_file: Optional[str] = None,
        base_url: Optional[str] = None,
        user_agent: Optional[str] = None,
        timeout: Optional[int] = None,
        auth: Optional[MyDotAuth] = None,
    ):
        self.base_url = base_url or self.BASE_URL
        self.user_agent = user_agent or self.USER_AGENT
        self.timeout = timeout or self.TIMEOUT

        self.auth = auth or MyDotAuth(session_file=session_file)

        if token:
            self.auth.login_with_token(token)

        self._session: Optional[aiohttp.ClientSession] = None
        self._wallet: Optional[WalletManager] = None

    async def __aenter__(self):
        self._session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, *args):
        if self._session:
            await self._session.close()
            self._session = None

    @property
    def http(self) -> aiohttp.ClientSession:
        if self._session is None:
            raise RuntimeError("Use 'async with MyDotClient(...) as client:' block.")
        return self._session

    @property
    def wallet(self) -> WalletManager:
        if self._wallet is None:
            self._wallet = WalletManager(self)
        return self._wallet

    def _headers(self) -> Dict[str, str]:
        headers = {
            "Accept": "application/json, text/plain, */*",
            "Origin": "https://mydot.one",
            "Referer": "https://mydot.one/",
            "User-Agent": self.user_agent,
        }
        if self.auth.token:
            headers["Cookie"] = f"__Secure-access_token={self.auth.token}"
        return headers

    async def _request(self, method: str, path: str, **kwargs) -> Any:
        url = f"{self.base_url}{path}"
        headers = kwargs.pop("headers", {})
        headers.update(self._headers())

        async with self.http.request(method, url, headers=headers, **kwargs) as resp:
            if resp.status == 401 and await self.auth.refresh():
                headers.update(self._headers())
                async with self.http.request(method, url, headers=headers, **kwargs) as r:
                    r.raise_for_status()
                    return await r.json() if "json" in r.content_type else await r.text()
            resp.raise_for_status()
            return await resp.json() if "json" in resp.content_type else await resp.text()

    async def _get(self, path: str, params: Dict = None) -> Any:
        return await self._request("GET", path, params=params)

    async def _post(self, path: str, json: Dict = None) -> Any:
        return await self._request("POST", path, json=json)

    async def _patch(self, path: str, json: Dict = None) -> Any:
        return await self._request("PATCH", path, json=json)

    async def _delete(self, path: str) -> Any:
        return await self._request("DELETE", path)

    async def login(self, username: str, password: str) -> bool:
        return self.auth.login(username, password)