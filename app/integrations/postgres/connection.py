from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .pool import PostgresPool

import asyncpg

from typing import (
    Any,
    AsyncGenerator,
    Iterable,
    List,
    Optional,
    Sequence,
    Type,
)

from contextlib import asynccontextmanager

from .types import PostgresResultT
from .settings import PostgresSettings

__all__ = ["PostgresConnection"]


class PostgresConnection:
    def __init__(
        self,
        pool: PostgresPool,
        connection: asyncpg.Connection,
    ) -> None:
        self._pool = pool
        self._connection = connection

    @property
    def settings(self) -> PostgresSettings:
        return self._pool.settings

    @property
    def is_closed(self) -> bool:
        return self._connection.is_closed()

    @property
    def is_in_transaction(self) -> bool:
        return self._connection.is_in_transaction()

    @asynccontextmanager
    async def transaction(self) -> AsyncGenerator[None, None]:
        async with self._connection.transaction():
            yield

    async def execute(
        self,
        query: str,
        *args: Any,
        timeout: Optional[float] = None,
    ) -> str:
        result = await self._connection.execute(query, *args, timeout=timeout)

        return result

    async def executemany(
        self,
        command: str,
        args: Iterable[Sequence[Any]],
        *,
        timeout: Optional[float] = None,
    ) -> None:
        await self._connection.executemany(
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
        records = await self._connection.fetch(
            query,
            *args,
            timeout=timeout,
        )

        results = [model.model_validate({**record}) for record in records]

        return results

    async def fetchmany(
        self,
        model: Type[PostgresResultT],
        query: str,
        args: Iterable[Sequence[Any]],
        *,
        timeout: Optional[float] = None,
    ) -> List[PostgresResultT]:
        records = await self._connection.fetchmany(
            query,
            args,
            timeout=timeout,
        )

        results = [model.model_validate({**record}) for record in records]

        return results

    async def fetchrow(
        self,
        model: Type[PostgresResultT],
        query: str,
        *args: Any,
        timeout: Optional[float] = None,
    ) -> Optional[PostgresResultT]:
        record = await self._connection.fetchrow(
            query,
            *args,
            timeout=timeout,
        )

        if record is None:
            return None

        return model.model_validate({**record})

    async def fetchval(
        self,
        query: str,
        *args: Any,
        column: int = 0,
        timeout: Optional[float] = None,
    ) -> Any:
        result = await self._connection.fetchval(
            query,
            *args,
            column=column,
            timeout=timeout,
        )

        return result
