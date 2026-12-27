from typing import Final, Literal, TypeAlias

__all__ = ["FileContentType", "FILE_CONTENT_TYPE"]


FileContentType: TypeAlias = Literal["file.content"]
FILE_CONTENT_TYPE: Final[FileContentType] = "file.content"
