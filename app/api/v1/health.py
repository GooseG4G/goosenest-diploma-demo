from typing import Dict

from asyncpg import PostgresError
from fastapi import APIRouter, Depends, HTTPException, status
from redis.asyncio import Redis
from redis.exceptions import RedisError

from integrations.postgres.connection import PostgresConnection
from integrations.redis import get_redis

from .depends import get_postgres_connection

__all__ = ["router"]

router = APIRouter(
    prefix="/health",
    tags=["health"],
)


def get_health_error(error: Exception) -> HTTPException:
    detail = "OSError"

    if isinstance(error, RedisError):
        detail = "RedisError"

    if isinstance(error, PostgresError):
        detail = "PostgresError"

    return HTTPException(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        detail=detail,
    )


@router.get("")
async def health(
    postgres: PostgresConnection = Depends(get_postgres_connection),
    redis: Redis = Depends(get_redis),
) -> Dict[str, str]:
    try:
        await postgres.fetchval("SELECT 1")
        await redis.ping()

    except (PostgresError, RedisError, OSError) as error:
        raise get_health_error(error) from error

    return {"status": "ok"}
