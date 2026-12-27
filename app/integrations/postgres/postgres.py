from functools import lru_cache
from typing import AsyncContextManager

from .pool import PostgresPool
from .connection import PostgresConnection
from .settings import get_postgres_settings

__all__ = [
    "get_postgres_pool",
    "get_postgres_connection",
]


@lru_cache(maxsize=1)
def get_postgres_pool() -> PostgresPool:
    return PostgresPool(get_postgres_settings())


def get_postgres_connection() -> AsyncContextManager[PostgresConnection]:
    return get_postgres_pool().acquire()
