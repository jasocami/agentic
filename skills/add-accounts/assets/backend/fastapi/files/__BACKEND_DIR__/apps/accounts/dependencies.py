from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from apps.accounts.models import User
from core.api_exceptions import ForbiddenError, UnauthorizedError
from core.database import DbSession
from core.security import decode_token

bearer_scheme = HTTPBearer(auto_error=False)


BearerCredentials = Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)]


def _user_from_access_token(
    credentials: HTTPAuthorizationCredentials | None,
    db: Session,
    *,
    verify_exp: bool,
) -> User:
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise UnauthorizedError("Not authenticated.")

    payload = decode_token(credentials.credentials, verify_exp=verify_exp)
    if payload is None or payload.get("type") != "access":
        raise UnauthorizedError("Invalid or expired access token.")

    raw_sub = payload.get("sub")
    if not isinstance(raw_sub, str) or not raw_sub.isdigit():
        raise UnauthorizedError("Invalid token subject.")

    user = db.get(User, int(raw_sub))
    if user is None or not user.is_active or user.deleted_at is not None:
        raise UnauthorizedError("User account is inactive or deleted.")

    return user


def get_current_user(credentials: BearerCredentials, db: DbSession) -> User:
    return _user_from_access_token(credentials, db, verify_exp=True)


def get_user_for_refresh(credentials: BearerCredentials, db: DbSession) -> User:
    """Accept an expired access token. Only for /auth/refresh, which also requires a valid refresh token."""
    return _user_from_access_token(credentials, db, verify_exp=False)


def get_current_staff_user(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    if not current_user.is_staff:
        raise ForbiddenError("Staff privileges required.")
    return current_user


CurrentUser = Annotated[User, Depends(get_current_user)]
CurrentStaffUser = Annotated[User, Depends(get_current_staff_user)]
RefreshingUser = Annotated[User, Depends(get_user_for_refresh)]
