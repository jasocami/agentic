from typing import Annotated

from fastapi import APIRouter, Body, status, Depends

from core.database import DbSession
from apps.accounts import examples, services
from apps.accounts.models import User
from apps.accounts.schemas import (
    AccountDelete,
    UserCreate,
    UserRegister,
    UserLogin,
    PasswordChange,
    ProfileUpdate,
    UserRead,
    RefreshTokenRequest,
    TokenPairResponse,
    TokenResponse,
    UserUpdate,
)
from apps.accounts.dependencies import CurrentUser, CurrentStaffUser, RefreshingUser, get_current_staff_user
from core.api_error_handlers import error_responses
from core.api_examples import response_examples
from core.api_exceptions import (
    ConflictError,
    ForbiddenError,
    InactiveUserError,
    IncorrectPasswordError,
    InvalidCredentialsError,
    NotFoundError,
    PasswordReuseError,
    UnauthorizedError,
)


auth_router = APIRouter(prefix="/auth", tags=["Authentication"])
accounts_router = APIRouter(
    prefix="/accounts",
    tags=["Accounts"],
    responses=error_responses(UnauthorizedError, ForbiddenError),
)


@auth_router.post(
    "/register",
    name="auth-register",
    summary="Register",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
    responses={**response_examples(201, examples.USER_READ), **error_responses(ConflictError)},
)
def register(data: Annotated[UserRegister, Body(openapi_examples=examples.USER_REGISTER)], db: DbSession) -> User:
    return services.create_user(db=db, schema=data)


@auth_router.post(
    "/refresh",
    name="auth-refresh",
    summary="Refresh tokens",
    response_model=TokenPairResponse,
    responses={**response_examples(200, examples.TOKEN_PAIR), **error_responses(UnauthorizedError)},
)
def refresh(
    data: Annotated[RefreshTokenRequest, Body(openapi_examples=examples.REFRESH_TOKEN_REQUEST)],
    current_user: RefreshingUser,
    db: DbSession,
) -> TokenPairResponse:
    access_token, refresh_token = services.refresh_access_token(db, current_user, data.refresh_token)
    return TokenPairResponse(access_token=access_token, refresh_token=refresh_token)


@auth_router.post(
    "/login",
    name="auth-login",
    summary="Log in",
    response_model=TokenResponse,
    responses={
        **response_examples(200, examples.TOKEN),
        **error_responses(InvalidCredentialsError, InactiveUserError),
    },
)
def login(data: Annotated[UserLogin, Body(openapi_examples=examples.USER_LOGIN)], db: DbSession) -> TokenResponse:
    user, access_token, refresh_token = services.login_user(
        db,
        email=data.email,
        password=data.password,
    )
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        user=UserRead.model_validate(user),
    )


@auth_router.post(
    "/logout",
    name="auth-logout",
    summary="Log out",
    status_code=status.HTTP_204_NO_CONTENT,
    responses=error_responses(UnauthorizedError),
)
def logout(
    data: Annotated[RefreshTokenRequest, Body(openapi_examples=examples.REFRESH_TOKEN_REQUEST)],
    current_user: RefreshingUser,
    db: DbSession,
) -> None:
    services.logout(db, current_user, data.refresh_token)


@auth_router.put(
    "/change-password",
    name="auth-change-password",
    summary="Change password",
    response_model=TokenPairResponse,
    responses={
        **response_examples(200, examples.TOKEN_PAIR),
        **error_responses(UnauthorizedError, IncorrectPasswordError, PasswordReuseError),
    },
)
def change_password(
    data: Annotated[PasswordChange, Body(openapi_examples=examples.PASSWORD_CHANGE)],
    current_user: CurrentUser,
    db: DbSession,
) -> TokenPairResponse:
    access_token, refresh_token = services.change_password(db=db, user=current_user, schema=data)
    return TokenPairResponse(access_token=access_token, refresh_token=refresh_token)


# ACCOUNTS ------------------------


@accounts_router.post(
    "",
    name="accounts-create",
    summary="Create user",
    response_model=UserRead,
    dependencies=[Depends(get_current_staff_user)],
    status_code=status.HTTP_201_CREATED,
    responses={**response_examples(201, examples.USER_READ), **error_responses(ConflictError)},
)
def create_user(data: Annotated[UserCreate, Body(openapi_examples=examples.USER_CREATE)], db: DbSession) -> User:
    return services.create_user(db=db, schema=data)


@accounts_router.get(
    "",
    name="accounts-list",
    summary="List users",
    response_model=list[UserRead],
    dependencies=[Depends(get_current_staff_user)],
    responses=response_examples(200, examples.USER_LIST),
)
def list_users(db: DbSession) -> list[User]:
    return services.get_users(db)


@accounts_router.get(
    "/me",
    name="accounts-me",
    summary="Get current user",
    response_model=UserRead,
    responses=response_examples(200, examples.USER_READ),
)
def me_get(current_user: CurrentUser) -> User:
    return current_user


@accounts_router.patch(
    "/me",
    name="accounts-update-me",
    summary="Update own name",
    response_model=UserRead,
    responses=response_examples(200, examples.USER_READ),
)
def update_me(
    data: Annotated[ProfileUpdate, Body(openapi_examples=examples.PROFILE_UPDATE)],
    current_user: CurrentUser,
    db: DbSession,
) -> User:
    return services.update_profile(db=db, user=current_user, schema=data)


@accounts_router.delete(
    "/me",
    name="accounts-delete-me",
    summary="Delete own account",
    response_model=None,
    status_code=status.HTTP_204_NO_CONTENT,
    responses=error_responses(IncorrectPasswordError),
)
def delete_me(
    data: Annotated[AccountDelete, Body(openapi_examples=examples.ACCOUNT_DELETE)],
    current_user: CurrentUser,
    db: DbSession,
) -> None:
    services.delete_own_account(db=db, user=current_user, schema=data)


@accounts_router.patch(
    "/{user_id}",
    name="accounts-update",
    summary="Update user",
    response_model=UserRead,
    status_code=status.HTTP_200_OK,
    responses={**response_examples(200, examples.USER_READ), **error_responses(NotFoundError, ConflictError)},
)
def update_user(
    user_id: int,
    data: Annotated[UserUpdate, Body(openapi_examples=examples.USER_UPDATE)],
    current_user: CurrentStaffUser,
    db: DbSession,
) -> User:
    return services.update_user(db=db, actor=current_user, user_id=user_id, schema=data)


@accounts_router.get(
    "/{user_id}",
    name="accounts-get",
    summary="Get user",
    response_model=UserRead,
    dependencies=[Depends(get_current_staff_user)],
    responses={**response_examples(200, examples.USER_READ), **error_responses(NotFoundError)},
)
def get_user(user_id: int, db: DbSession) -> User:
    return services.get_user(db=db, user_id=user_id)


@accounts_router.delete(
    "/{user_id}",
    name="accounts-delete",
    summary="Delete user",
    response_model=None,
    status_code=status.HTTP_204_NO_CONTENT,
    responses=error_responses(NotFoundError),
)
def delete_user(user_id: int, current_user: CurrentStaffUser, db: DbSession) -> None:
    services.delete_user(db=db, actor=current_user, user_id=user_id)


router = APIRouter()
router.include_router(auth_router)
router.include_router(accounts_router)
