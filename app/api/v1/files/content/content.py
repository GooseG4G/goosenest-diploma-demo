from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import FileResponse

from integrations.postgres.files.models import PostgresFile

from ..depends import get_file
from ..storage import get_file_path
from .types import FILE_CONTENT_TYPE

__all__ = ["router"]

router = APIRouter(
    prefix="/{file_id}/content",
)


@router.get(
    "",
    name=FILE_CONTENT_TYPE,
    response_class=FileResponse,
)
def read_content(file: PostgresFile = Depends(get_file)) -> FileResponse:
    path = get_file_path(file.file_id)

    if not path.is_file():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Content not found",
        )

    return FileResponse(
        path,
        filename=file.name or f"{file.file_id}.bin",
        media_type="application/octet-stream",
    )
