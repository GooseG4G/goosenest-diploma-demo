from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel

__all__ = ["PostgresFile"]


class PostgresFile(BaseModel):
    file_id: UUID
    name: Optional[str]
    size: int
    created_at: datetime
    updated_at: datetime
