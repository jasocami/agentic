from typing import Annotated

from fastapi import APIRouter, Body, status

from apps.items import examples, services
from apps.items.models import Item
from apps.items.schemas import ItemCreate, ItemRead, ItemUpdate
from core.api_error_handlers import error_responses
from core.api_examples import response_examples
from core.api_exceptions import ItemNameExistsError, NotFoundError
from core.database import DbSession


router = APIRouter(prefix="/items", tags=["Items"])


@router.get(
    "",
    name="items-list",
    summary="List items",
    response_model=list[ItemRead],
    responses=response_examples(200, examples.ITEM_LIST),
)
def list_items(db: DbSession) -> list[Item]:
    return services.get_items(db)


@router.post(
    "",
    name="items-create",
    summary="Create item",
    response_model=ItemRead,
    status_code=status.HTTP_201_CREATED,
    responses={**response_examples(201, examples.ITEM_READ), **error_responses(ItemNameExistsError)},
)
def create_item(data: Annotated[ItemCreate, Body(openapi_examples=examples.ITEM_CREATE)], db: DbSession) -> Item:
    return services.create_item(db, data)


@router.patch(
    "/{item_id}",
    name="items-update",
    summary="Update item",
    response_model=ItemRead,
    responses={
        **response_examples(200, examples.ITEM_READ),
        **error_responses(NotFoundError, ItemNameExistsError),
    },
)
def update_item(
    item_id: int,
    data: Annotated[ItemUpdate, Body(openapi_examples=examples.ITEM_UPDATE)],
    db: DbSession,
) -> Item:
    return services.update_item(db, item_id, data)


@router.delete(
    "/{item_id}",
    name="items-delete",
    summary="Delete item",
    response_model=None,
    status_code=status.HTTP_204_NO_CONTENT,
    responses=error_responses(NotFoundError),
)
def delete_item(item_id: int, db: DbSession) -> None:
    services.delete_item(db, item_id)
