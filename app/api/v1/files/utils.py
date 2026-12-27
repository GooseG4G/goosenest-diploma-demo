from integrations.postgres.files.models import PostgresFile

from .content.models import FileContentEntity, FileContentMeta
from .models import FileEntity, FileMeta

__all__ = ["get_file_entity"]


def get_file_entity(file: PostgresFile) -> FileEntity:
    href = f"/api/v1/files/{file.file_id}"

    meta = FileMeta(
        href=href,
    )

    content = FileContentEntity(
        meta=FileContentMeta(
            href=f"{href}/content",
        ),
    )

    result = FileEntity(
        meta=meta,
        file_id=file.file_id,
        name=file.name,
        size=file.size,
        created_at=file.created_at,
        updated_at=file.updated_at,
        content=content,
    )

    return result
