from functools import lru_cache

from redis.asyncio import Redis

from .settings import RedisSettings

__all__ = ["get_redis_settings", "get_redis"]


@lru_cache(maxsize=1)
def get_redis_settings() -> RedisSettings:
    return RedisSettings()


@lru_cache(maxsize=1)
def get_redis() -> Redis:
    settings = get_redis_settings()

    redis = Redis(
        host=settings.host,
        port=settings.port,
        username=settings.username,
        password=settings.password,
        socket_timeout=settings.socket_timeout.total_seconds(),
    )

    return redis
