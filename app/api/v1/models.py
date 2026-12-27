from typing import Generic, List, TypeVar

from pydantic import BaseModel

__all__ = ["EntityMeta", "EntityResource", "EntitiesResource"]


class EntityMeta(BaseModel):
    type: str
    href: str


EntityMetaT = TypeVar("EntityMetaT", bound=EntityMeta)


class EntityResource(BaseModel, Generic[EntityMetaT]):
    meta: EntityMetaT


EntityResourceT = TypeVar("EntityResourceT", bound=EntityResource)


class EntitiesResource(
    EntityResource[EntityMetaT], Generic[EntityMetaT, EntityResourceT]
):
    items: List[EntityResourceT]
