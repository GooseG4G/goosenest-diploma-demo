from typing import Optional

from pydantic import BaseModel, Field

__all__ = ["FilesQuery"]


class FilesQuery(BaseModel):
    name: Optional[str] = Field(
        default=None,
        alias="name.eq",
    )

    limit: int = Field(
        default=20,
        ge=1,
        le=1000,
    )

    offset: int = Field(
        default=0,
        ge=0,
    )
