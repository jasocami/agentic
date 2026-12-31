from typing import Annotated

from fastapi import APIRouter, Body, status

from apps.accounts.dependencies import CurrentUser
from apps.__APP__ import examples, services
from apps.__APP__.models import __MODEL__
from apps.__APP__.schemas import __MODEL__Create, __MODEL__Read, __MODEL__Update
from core.api_error_handlers import error_responses
from core.api_examples import response_examples
from core.api_exceptions import __MODEL__NameExistsError, NotFoundError, UnauthorizedError
from core.database import DbSession


__MANY___router = APIRouter(prefix="/__MANY_SLUG__", tags=["__MANY_TITLE__"])


@__MANY___router.get(
    "",
    name="__APP_SLUG__-__MANY_SLUG__-list",
    summary="List __MANY_LABEL__",
    response_model=list[__MODEL__Read],
    responses=response_examples(200, examples.__ONE_CONST___LIST),
)
def list___MANY__(current_user: CurrentUser, db: DbSession) -> list[__MODEL__]:
    return services.get___MANY__(db, current_user.id)


@__MANY___router.post(
    "",
    name="__APP_SLUG__-__MANY_SLUG__-create",
    summary="Create __ONE_LABEL__",
    response_model=__MODEL__Read,
    status_code=status.HTTP_201_CREATED,
    responses={**response_examples(201, examples.__ONE_CONST___READ), **error_responses(__MODEL__NameExistsError)},
)
def create___ONE__(
    data: Annotated[__MODEL__Create, Body(openapi_examples=examples.__ONE_CONST___CREATE)],
    current_user: CurrentUser,
    db: DbSession,
) -> __MODEL__:
    return services.create___ONE__(db, current_user.id, data)


@__MANY___router.patch(
    "/{__ONE___id}",
    name="__APP_SLUG__-__MANY_SLUG__-update",
    summary="Update __ONE_LABEL__",
    response_model=__MODEL__Read,
    responses={
        **response_examples(200, examples.__ONE_CONST___READ),
        **error_responses(NotFoundError, __MODEL__NameExistsError),
    },
)
def update___ONE__(
    __ONE___id: int,
    data: Annotated[__MODEL__Update, Body(openapi_examples=examples.__ONE_CONST___UPDATE)],
    current_user: CurrentUser,
    db: DbSession,
) -> __MODEL__:
    return services.update___ONE__(db, current_user.id, __ONE___id, data)


@__MANY___router.delete(
    "/{__ONE___id}",
    name="__APP_SLUG__-__MANY_SLUG__-delete",
    summary="Delete __ONE_LABEL__",
    response_model=None,
    status_code=status.HTTP_204_NO_CONTENT,
    responses=error_responses(NotFoundError),
)
def delete___ONE__(__ONE___id: int, current_user: CurrentUser, db: DbSession) -> None:
    services.delete___ONE__(db, current_user.id, __ONE___id)


router = APIRouter(prefix="/__APP_SLUG__", responses=error_responses(UnauthorizedError))
router.include_router(__MANY___router)
