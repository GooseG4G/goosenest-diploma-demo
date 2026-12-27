from fastapi import APIRouter, status

from .content import router as content_router
from .create import create_file
from .read import read_file, read_files
from .types import FILE_TYPE

__all__ = ["router"]

router = APIRouter(
    prefix="/files",
    tags=["files"],
)

router.add_api_route(
    "",
    create_file,
    methods=["POST"],
    status_code=status.HTTP_201_CREATED,
)

router.add_api_route(
    "",
    read_files,
    methods=["GET"],
)

router.add_api_route(
    "/{file_id}",
    read_file,
    methods=["GET"],
    name=FILE_TYPE,
)

router.include_router(content_router)
