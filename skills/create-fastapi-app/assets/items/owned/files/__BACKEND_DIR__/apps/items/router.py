from typing import Annotated

from fastapi import APIRouter, Body, status

from apps.accounts.dependencies import CurrentUser
from apps.items import examples, services
from apps.items.models import Item
from apps.items.schemas import ItemCreate, ItemRead, ItemUpdate
from core.api_error_handlers import error_responses
from core.api_examples import response_examples
from core.api_exceptions import ItemNameExistsError, NotFoundError, UnauthorizedError
from core.database import DbSession


router = APIRouter(prefix="/items", tags=["Items"], responses=error_responses(UnauthorizedError))


@router.get(
    "",
    name="items-list",
    summary="List items",
    response_model=list[ItemRead],
    responses=response_examples(200, examples.ITEM_LIST),
)
def list_items(current_user: CurrentUser, db: DbSession) -> list[Item]:
    return services.get_items(db, current_user.id)


@router.post(
    "",
    name="items-create",
    summary="Create item",
    response_model=ItemRead,
    status_code=status.HTTP_201_CREATED,
    responses={**response_examples(201, examples.ITEM_READ), **error_responses(ItemNameExistsError)},
)
def create_item(
    data: Annotated[ItemCreate, Body(openapi_examples=examples.ITEM_CREATE)],
    current_user: CurrentUser,
    db: DbSession,
) -> Item:
    return services.create_item(db, current_user.id, data)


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
    current_user: CurrentUser,
    db: DbSession,
) -> Item:
    return services.update_item(db, current_user.id, item_id, data)


@router.delete(
    "/{item_id}",
    name="items-delete",
    summary="Delete item",
    response_model=None,
    status_code=status.HTTP_204_NO_CONTENT,
    responses=error_responses(NotFoundError),
)
def delete_item(item_id: int, current_user: CurrentUser, db: DbSession) -> None:
    services.delete_item(db, current_user.id, item_id)
