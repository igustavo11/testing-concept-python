import asyncio

from app.schemas import ItemCreate
from app.service import ItemService


def test_create_item_with_asyncio_run():
    service = ItemService()
    new_item = ItemCreate(name="Notebook", price=2000.0)
    result = asyncio.run(service.create_item(new_item))

    assert result.name == "Notebook"
    assert result.price == 2000.0
    assert result.id is not None


def test_delete_item_with_asyncio_run():
    service = ItemService()
    new_item = ItemCreate(name="Mouse", price=50.0)
    created_item = asyncio.run(service.create_item(new_item))
    deleted_item = asyncio.run(service.delete_item(created_item.id))

    assert deleted_item is not None
    assert len(service.db) == 0
