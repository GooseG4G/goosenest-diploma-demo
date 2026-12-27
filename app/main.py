from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI

from api.v1 import router as v1_router
from integrations.postgres import get_postgres_pool
from integrations.redis import get_redis

__all__ = ["app"]


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, None]:
    async with get_postgres_pool(), get_redis():
        yield


app = FastAPI(
    title="GooseNest File Storage",
    lifespan=lifespan,
)

app.include_router(v1_router)
