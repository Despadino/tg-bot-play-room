import asyncio
import json
import os
from contextlib import asynccontextmanager
from functools import wraps
from typing import Annotated, Any, Awaitable, Callable, Dict, Optional, Union
from uuid import UUID

import aiohttp

from app.core.logger import logger


def retry_request(
    max_retries: int = 15, initial_delay: float = 1.0, backoff_factor: float = 2.0
):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            delay = initial_delay
            for attempt in range(1, max_retries + 1):
                try:
                    return await func(*args, **kwargs)
                except (
                    aiohttp.ClientError,
                    asyncio.TimeoutError,
                    json.JSONDecodeError,
                ) as e:
                    await asyncio.sleep(delay)
                    delay *= backoff_factor
                    logger.error(e)
            raise RuntimeError("Should never reach this point")

        return wrapper

    return decorator


class HttpClient:
    def __init__(self):
        self.session: Optional[aiohttp.ClientSession] = None
        self.auth = None

    async def __aenter__(self):
        await self.init_session()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close_session()

    @asynccontextmanager
    async def context(self):
        try:
            await self.init_session()
            yield self
        finally:
            await self.close_session()

    async def init_session(self):
        if self.session is None or self.session.closed:
            self.session = aiohttp.ClientSession()

    async def close_session(self):
        if self.session and not self.session.closed:
            await self.session.close()
        self.session = None

    async def get_session(self) -> aiohttp.ClientSession:
        if not self.session or self.session.closed:
            await self.init_session()
        return self.session

    @retry_request()
    async def request(
        self,
        method: str,
        url: str,
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        timeout: float = 10.0,
    ):
        session = await self.get_session()
        async with session.request(
            method=method.upper(),
            url=url,
            auth=self.auth,
            headers=headers,
            params=params,
            data=data,
            json=json_data,
            timeout=aiohttp.ClientTimeout(total=timeout),
        ) as response:
            if response.status != 200:
                logger.error(
                    f"\n\n\t ststus: {response.status} \n\t url: {url} \n\t data: {await response.json()} \n"
                )
            return response.status, await response.json()

    async def get(
        self,
        url: str,
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        timeout: float = 10.0,
    ):
        return await self.request(
            "GET",
            url,
            headers=headers,
            params=params,
            timeout=timeout,
        )

    async def post(
        self,
        url: str,
        headers: Optional[Dict[str, str]] = None,
        data: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        timeout: float = 10.0,
    ):
        return await self.request(
            "POST",
            url,
            headers=headers,
            data=data,
            json_data=json_data,
            timeout=timeout,
        )

    async def put(
        self,
        url: str,
        headers: Optional[Dict[str, str]] = None,
        data: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        timeout: float = 10.0,
    ):
        return await self.request(
            "PUT", url, headers=headers, data=data, json_data=json_data, timeout=timeout
        )

    async def delete(
        self, url: str, headers: Optional[Dict[str, str]] = None, timeout: float = 10.0
    ):
        return await self.request("DELETE", url, headers=headers, timeout=timeout)

    async def patch(
        self,
        url: str,
        headers: Optional[Dict[str, str]] = None,
        data: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        timeout: float = 10.0,
    ):
        return await self.request(
            "PATCH",
            url,
            headers=headers,
            data=data,
            json_data=json_data,
            timeout=timeout,
        )

    def __call__(self):
        return self

    # @staticmethod
    # async def get_client():
    #     async with HttpClient() as client:
    #         yield client
