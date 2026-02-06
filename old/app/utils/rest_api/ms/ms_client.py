from functools import wraps
from typing import Any, Dict, List, Optional
from urllib.parse import urljoin

import aiohttp

from app.core.logger import logger
from app.core.settings import settings

from ..http_client import HttpClient


def build_url(func):
    """Декоратор для преобразования URL"""

    @wraps(func)
    async def wrapper(self, **kwargs):
        url = kwargs.get("url")
        if not url.startswith(self.base_url):
            url = urljoin(self.base_url.rstrip("/") + "/", url.lstrip("/"))
        kwargs["url"] = url
        return await func(self, **kwargs)

    return wrapper


class MsClient:
    def __init__(self, client: HttpClient, token: Optional[str] = None):
        self.client = client
        self.token = token
        self.client.auth = aiohttp.BasicAuth(settings.MS_LOGIN, settings.MS_PASSWORD)
        self.base_url = "https://api.moysklad.ru/api/remap/1.2"
        self.headers = {
            # "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
            "Accept-Encoding": "gzip",
        }

    @build_url
    async def get(self, url: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        status, result = await self.client.get(url, headers=self.headers, params=params)
        return result

    async def get_all(self, url: str, params: Optional[Dict] = None) -> List[Dict]:
        all_data = []
        limit = 100
        offset = 0

        while True:
            params = {"limit": limit, "offset": offset, **(params or {})}

            response = await self.get(url=url, params=params)
            rows = response.get("rows", [])
            all_data.extend(rows)

            if len(rows) < limit:
                break

            offset += limit

        return all_data

    @build_url
    async def post(self, url: str, json_data: Dict[str, Any]) -> Dict[str, Any]:
        status, result = await self.client.post(
            url, headers=self.headers, json_data=json_data
        )
        return result

    @build_url
    async def put(self, url: str, json_data: Dict[str, Any]) -> Dict[str, Any]:
        status, result = await self.client.put(
            url, headers=self.headers, json_data=json_data
        )
        return result

    @build_url
    async def patch(self, url: str, json_data: Dict[str, Any]) -> Dict[str, Any]:
        status, result = await self.client.patch(
            url, headers=self.headers, json_data=json_data
        )
        return result

    @build_url
    async def delete(self, url: str) -> Dict[str, Any]:
        status, result = await self.client.delete(url, headers=self.headers)
        return result
