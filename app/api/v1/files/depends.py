from uuid import UUID

from fastapi import HTTPException, status

from integrations.postgres import get_postgres_connection
from integrations.postgres.files.models import PostgresFile
from integrations.redis import get_redis, get_redis_settings

__all__ = ["get_file"]


async def get_file(file_id: UUID) -> PostgresFile:
    key = f"file:{file_id}"
    redis = get_redis()
    value = await redis.get(key)

    if value is not None:
        return PostgresFile.model_validate_json(value)

    async with get_postgres_connection() as postgres:
        file = await postgres.fetchrow(
            PostgresFile,
            "SELECT * FROM files WHERE file_id = $1",
            file_id,
        )

    if file is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found",
        )

    await redis.setex(
        key,
        get_redis_settings().ttl,
        file.model_dump_json(),
    )

    return file
