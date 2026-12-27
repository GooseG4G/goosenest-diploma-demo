from datetime import datetime
from typing import Optional
from uuid import UUID

from ..models import EntitiesResource, EntityMeta, EntityResource
from .content.models import FileContentEntity
from .types import FILE_TYPE, FileType

__all__ = ["FileMeta", "FileListMeta", "FileEntity", "FileEntities"]


class FileMeta(EntityMeta):
    type: FileType = FILE_TYPE


class FileListMeta(FileMeta):
    total: int
    offset: int
    limit: int


class FileEntity(EntityResource[FileMeta]):
    file_id: UUID
    name: Optional[str]
    size: int
    created_at: datetime
    updated_at: datetime
    content: FileContentEntity


class FileEntities(EntitiesResource[FileListMeta, FileEntity]): ...
