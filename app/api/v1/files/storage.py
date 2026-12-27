from pathlib import Path
from uuid import UUID

__all__ = ["get_file_path"]


def get_file_path(file_id: UUID) -> Path:
    prefix = file_id.hex

    filepath = (
        Path("/data")
        / prefix[:2]
        / prefix[2:4]
        / str(file_id)
    )

    return filepath
