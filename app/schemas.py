from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class Item(BaseModel):
    id: UUID
    name: str
    description: Optional[str] = None
    price: float


class ItemCreate(Item):
    pass

    class Config:
        from_attributes = True


class ItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None


class ItemDelete(BaseModel):
    pass


class ItemList(BaseModel):
    items: list[Item]


class ItemResponse(Item):
    id: UUID

    class Config:
        from_attributes = True
