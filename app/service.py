from asyncio import run
from typing import List, Optional
from uuid import UUID, uuid4

from .schemas import ItemCreate, ItemResponse, ItemUpdate


class ItemService:
    def __init__(self):
        # simulate database in memory
        self.db: List[dict] = []

    async def create_item(self, item: ItemCreate) -> ItemResponse:
        new_item = item.model_dump()
        new_item["id"] = uuid4()
        self.db.append(new_item)
        return ItemResponse(**new_item)

    def get_items(self) -> List[ItemResponse]:
        items = [ItemResponse(**item) for item in self.db]
        return items

    async def update_item(
        self, item_id: UUID, data: ItemUpdate
    ) -> Optional[ItemResponse]:
        for item in self.db:
            if item["id"] == item_id:
                item.update(data.model_dump(exclude_unset=True))
                return ItemResponse(**item)
        return None

    async def delete_item(self, item_id: UUID) -> Optional[ItemResponse]:
        for item in self.db:
            if item["id"] == item_id:
                self.db.remove(item)
                return ItemResponse(**item)
        return None
