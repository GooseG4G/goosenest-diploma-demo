from typing import Final, Literal, TypeAlias

__all__ = ["FileType", "FILE_TYPE"]


FileType: TypeAlias = Literal["file"]
FILE_TYPE: Final[FileType] = "file"
