from typing import Annotated, List

from fastapi import Depends, Query

from integrations.postgres.connection import PostgresConnection
from integrations.postgres.files.models import PostgresFile

from ..depends import get_postgres_connection
from .depends import get_file
from .models import FileEntities, FileEntity, FileListMeta
from .query import FilesQuery
from .utils import get_file_entity

__all__ = ["read_file", "read_files"]


async def read_file(
    file: PostgresFile = Depends(get_file),
) -> FileEntity:
    return get_file_entity(file)


async def read_files(
    query: Annotated[FilesQuery, Query()],
    postgres: PostgresConnection = Depends(get_postgres_connection),
) -> FileEntities:
    where = ""
    params: List[str] = []

    if query.name is not None:
        where = " WHERE name = $1"
        params.append(query.name)

    sql = f"""
        SELECT *
        FROM files{where}
        ORDER BY created_at DESC, file_id
        LIMIT ${len(params) + 1}
        OFFSET ${len(params) + 2}
    """

    async with postgres.transaction():
        await postgres.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ")

        total = await postgres.fetchval(
            "SELECT count(*) FROM files" + where,
            *params,
        )

        rows = await postgres.fetch(
            PostgresFile,
            sql,
            *params,
            query.limit,
            query.offset,
        )

    return FileEntities(
        meta=FileListMeta(
            href="/api/v1/files",
            total=total,
            offset=query.offset,
            limit=query.limit,
        ),
        items=[get_file_entity(row) for row in rows],
    )
