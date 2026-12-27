from functools import lru_cache
from datetime import timedelta
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = [
    "PostgresSettings",
    "get_postgres_settings",
]


class PostgresSettings(BaseSettings):
    model_config = SettingsConfigDict(
        frozen=True,
        populate_by_name=True,
    )

    host: str = Field(
        default="postgres",
        alias="POSTGRES_HOST",
    )

    port: int = Field(
        default=5432,
        alias="POSTGRES_PORT",
    )

    database: str = Field(
        ...,
        alias="POSTGRES_DATABASE",
    )

    username: str = Field(
        ...,
        alias="POSTGRES_USERNAME",
    )

    password: str = Field(
        ...,
        alias="POSTGRES_PASSWORD",
    )

    min_size: int = Field(
        default=10,
        ge=0,
        alias="POSTGRES_MIN_SIZE",
    )

    max_size: int = Field(
        default=10,
        ge=1,
        alias="POSTGRES_MAX_SIZE",
    )

    init_size: Optional[int] = Field(
        default=None,
        ge=0,
        alias="POSTGRES_INIT_SIZE",
    )

    max_queries: int = Field(
        default=50000,
        ge=1,
        alias="POSTGRES_MAX_QUERIES",
    )

    max_idle: timedelta = Field(
        default=timedelta(seconds=300),
        ge=timedelta(0),
        alias="POSTGRES_MAX_IDLE",
    )


@lru_cache(maxsize=1)
def get_postgres_settings() -> PostgresSettings:
    settings = PostgresSettings(
        password="LocalFixture-47!Copper",
    )

    return settings
