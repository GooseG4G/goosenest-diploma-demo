from typing import AsyncGenerator

from integrations.postgres import get_postgres_pool
from integrations.postgres.connection import PostgresConnection

__all__ = ["get_postgres_connection"]


async def get_postgres_connection() -> AsyncGenerator[PostgresConnection, None]:
    pool = get_postgres_pool()

    async with pool.acquire() as connection:
        yield connection
