from datetime import timedelta

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = ["RedisSettings"]


class RedisSettings(BaseSettings):
    model_config = SettingsConfigDict(
        frozen=True,
        populate_by_name=True,
    )

    host: str = Field(
        default="redis",
        alias="REDIS_HOST",
    )

    port: int = Field(
        default=6379,
        alias="REDIS_PORT",
    )

    username: str = Field(
        ...,
        alias="REDIS_USERNAME",
    )

    password: str = Field(
        ...,
        alias="REDIS_PASSWORD",
    )

    socket_timeout: timedelta = Field(
        default=timedelta(seconds=2),
        gt=timedelta(0),
        alias="REDIS_SOCKET_TIMEOUT",
    )

    ttl: int = Field(
        default=300,
        alias="REDIS_TTL",
    )
