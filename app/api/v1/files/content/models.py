from ...models import EntityMeta, EntityResource
from .types import FILE_CONTENT_TYPE, FileContentType

__all__ = ["FileContentMeta", "FileContentEntity"]


class FileContentMeta(EntityMeta):
    type: FileContentType = FILE_CONTENT_TYPE


class FileContentEntity(EntityResource[FileContentMeta]):
    pass
