from app.core.enum.redis_db import RedisDB
import redis.asyncio as redis
from typing import Optional
from app.core.settings import settings
from contextlib import asynccontextmanager


class RedisClient:
    """Упрощенный асинхронный Redis клиент"""
    
    def __init__(self, db: RedisDB):
        self._client = redis.from_url(
            settings.redis_url(db),
            decode_responses=True,
            encoding="utf-8"
        )
    
    async def __aenter__(self):
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()
    
    async def close(self):
        """Закрытие соединения"""
        await self._client.close()
    
    async def set_value(self, key: str, value: str, expire: Optional[int] = None) -> bool:
        """Установить значение"""
        if expire:
            return await self._client.setex(key, expire, value)
        return await self._client.set(key, value)
    
    async def get_value(self, key: str) -> Optional[str]:
        """Получить значение"""
        return await self._client.get(key)
    
    async def delete_key(self, key: str) -> bool:
        """Удалить ключ"""
        return await self._client.delete(key) > 0
    
    async def exists_key(self, key: str) -> bool:
        """Проверить существование ключа"""
        return await self._client.exists(key) > 0
    
    async def get_keys(self, pattern: str = "*") -> list[str]:
        """Получить все ключи по шаблону"""
        return await self._client.keys(pattern)
    
    async def incr(self, key: str) -> int:
        """Инкрементировать значение"""
        return await self._client.incr(key)
    
    async def expire(self, key: str, seconds: int) -> bool:
        """Установить время жизни ключа"""
        return await self._client.expire(key, seconds)
    
    async def ttl(self, key: str) -> int:
        """Получить оставшееся время жизни ключа"""
        return await self._client.ttl(key)


# Упрощенная фабрика для dependency injection
@asynccontextmanager
async def redis_client(db: RedisDB):
    async with RedisClient(db) as client:
        yield client