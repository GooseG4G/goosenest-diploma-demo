from pathlib import Path
from shutil import copyfileobj
from typing import BinaryIO
from uuid import uuid4

from fastapi import UploadFile
from starlette.concurrency import run_in_threadpool

from integrations.postgres import get_postgres_connection
from integrations.postgres.files.models import PostgresFile

from .models import FileEntity
from .storage import get_file_path
from .utils import get_file_entity

__all__ = ["create_file"]


def _save_file(path: Path, stream: BinaryIO) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("xb") as output:
        copyfileobj(stream, output)
        return output.tell()


async def create_file(file: UploadFile) -> FileEntity:
    file_id = uuid4()
    path = get_file_path(file_id)

    filename = (file.filename or "").replace("\\", "/")
    name = Path(filename).name.strip()

    try:
        size = await run_in_threadpool(
            _save_file,
            path,
            file.file,
        )

        async with get_postgres_connection() as postgres:
            row = await postgres.fetchrow(
                PostgresFile,
                """
                INSERT INTO files (file_id, name, size)
                VALUES ($1, $2, $3)
                RETURNING *
                """,
                file_id,
                name or None,
                size,
            )

    except FileExistsError:
        raise

    except Exception:
        path.unlink(missing_ok=True)
        raise

    return get_file_entity(row)
