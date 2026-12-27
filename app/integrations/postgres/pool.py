from __future__ import annotations

import json
import asyncpg

from contextlib import asynccontextmanager
from datetime import timedelta
from types import TracebackType
from typing import (
    Any,
    AsyncGenerator,
    Generator,
    Iterable,
    List,
    Optional,
    Sequence,
    Type,
)

from .connection import PostgresConnection
from .settings import PostgresSettings, get_postgres_settings
from .types import PostgresResultT

__all__ = ["PostgresPool"]


class PostgresPool:
    def __init__(self, settings: Optional[PostgresSettings] = None) -> None:
        self._settings = settings if settings is not None else get_postgres_settings()

        self._pool: Optional[asyncpg.Pool] = None

    @property
    def settings(self) -> PostgresSettings:
        return self._settings

    @property
    def init_size(self) -> int:
        return self._get_pool().get_init_size()

    @property
    def min_size(self) -> int:
        return self._get_pool().get_min_size()

    @property
    def max_size(self) -> int:
        return self._get_pool().get_max_size()

    @property
    def size(self) -> int:
        return self._get_pool().get_size()

    @property
    def idle_size(self) -> int:
        return self._get_pool().get_idle_size()

    @property
    def max_queries(self) -> int:
        return self._settings.max_queries

    @property
    def max_idle(self) -> timedelta:
        return self._settings.max_idle

    @property
    def is_closing(self) -> bool:
        return self._pool is None or self._pool.is_closing()

    def _get_pool(self) -> asyncpg.Pool:
        if self._pool is None:
            raise asyncpg.InterfaceError("pool is not available.")

        return self._pool

    @staticmethod
    async def _set_codecs(connection: asyncpg.Connection) -> None:
        for type_name in ("json", "jsonb"):
            await connection.set_type_codec(
                type_name,
                schema="pg_catalog",
                encoder=json.dumps,
                decoder=json.loads,
                format="text",
            )

    def __await__(self) -> Generator[Any, None, PostgresPool]:
        return self.__aenter__().__await__()

    async def __aenter__(self) -> PostgresPool:
        if self._pool is not None:
            return self

        self._pool = await asyncpg.create_pool(
            host=self._settings.host,
            port=self._settings.port,
            database=self._settings.database,
            user=self._settings.username,
            password=self._settings.password,
            min_size=self._settings.min_size,
            max_size=self._settings.max_size,
            init_size=self._settings.init_size,
            max_queries=self._settings.max_queries,
            max_inactive_connection_lifetime=(self._settings.max_idle.total_seconds()),
            init=self._set_codecs,
        )

        return self

    async def __aexit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc: Optional[BaseException],
        traceback: Optional[TracebackType],
    ) -> None:
        await self.close()

    @asynccontextmanager
    async def acquire(self) -> AsyncGenerator[PostgresConnection, None]:
        async with self._get_pool().acquire() as connection:
            yield PostgresConnection(self, connection)

    async def close(self) -> None:
        if self._pool is None:
            return None

        await self._pool.close()
        self._pool = None

    def terminate(self) -> None:
        if self._pool is None:
            return None

        self._pool.terminate()
        self._pool = None

    async def execute(
        self,
        query: str,
        *args: Any,
        timeout: Optional[float] = None,
    ) -> str:
        async with self.acquire() as connection:
            result = await connection.execute(
                query,
                *args,
                timeout=timeout,
            )

        return result

    async def executemany(
        self,
        command: str,
        args: Iterable[Sequence[Any]],
        *,
        timeout: Optional[float] = None,
    ) -> None:
        async with self.acquire() as connection:
            await connection.executemany(
                command,
                args,
                timeout=timeout,
            )

    async def fetch(
        self,
        model: Type[PostgresResultT],
        query: str,
        *args: Any,
        timeout: Optional[float] = None,
    ) -> List[PostgresResultT]:
        async with self.acquire() as connection:
            results = await connection.fetch(
                model,
                query,
                *args,
                timeout=timeout,
            )

        return results

    async def fetchmany(
        self,
        model: Type[PostgresResultT],
        query: str,
        args: Iterable[Sequence[Any]],
        *,
        timeout: Optional[float] = None,
    ) -> List[PostgresResultT]:
        async with self.acquire() as connection:
            results = await connection.fetchmany(
                model,
                query,
                args,
                timeout=timeout,
            )

        return results

    async def fetchrow(
        self,
        model: Type[PostgresResultT],
        query: str,
        *args: Any,
        timeout: Optional[float] = None,
    ) -> Optional[PostgresResultT]:
        async with self.acquire() as connection:
            result = await connection.fetchrow(
                model,
                query,
                *args,
                timeout=timeout,
            )

        return result

    async def fetchval(
        self,
        query: str,
        *args: Any,
        column: int = 0,
        timeout: Optional[float] = None,
    ) -> Any:
        async with self.acquire() as connection:
            result = await connection.fetchval(
                query,
                *args,
                column=column,
                timeout=timeout,
            )

        return result
