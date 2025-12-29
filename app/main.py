from typing import List
from uuid import UUID

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import RedirectResponse

from .schemas import ItemCreate, ItemResponse, ItemUpdate
from .service import ItemService

app = FastAPI(
    title="test",
    description="",
    version="1.0.0",
)

service = ItemService()


@app.get("/", include_in_schema=False)
async def redirect_to_docs():
    return RedirectResponse(url="/docs")


@app.post(
    "/items",
    response_model=ItemResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_item(item: ItemCreate):
    return await service.create_item(item)


@app.get(
    "/items",
    response_model=List[ItemResponse],
)
async def read_items():
    return service.get_items()


@app.put(
    "/items/{item_id}",
    response_model=ItemResponse,
)
async def update_item(item_id: UUID, item_update: ItemUpdate):
    updated_item = await service.update_item(item_id, item_update)
    if not updated_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
        )
    return updated_item


@app.delete(
    "/items/{item_id}",
    response_model=ItemResponse,
)
async def delete_item(item_id: UUID):
    deleted_item = await service.delete_item(item_id)
    if not deleted_item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return deleted_item
