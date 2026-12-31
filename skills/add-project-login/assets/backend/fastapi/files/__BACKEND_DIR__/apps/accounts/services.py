import uuid

from datetime import UTC, datetime, timedelta

from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from apps.accounts.models import RefreshToken, User
from config.settings import settings
from apps.accounts.schemas import AccountDelete, PasswordChange, UserCreate, UserRegister, UserUpdate, ProfileUpdate
from core.api_exceptions import (
    EmailAlreadyExistsError,
    ForbiddenError,
    InvalidCredentialsError,
    UnauthorizedError,
    InactiveUserError,
    PasswordReuseError,
    IncorrectPasswordError,
    NotFoundError,
)
from core.security import (
    hash_password,
    hash_refresh_token,
    verify_and_update_password,
    DUMMY_HASH,
    create_access_token,
    create_refresh_token,
    decode_token,
)


def create_user(db: Session, schema: UserRegister) -> User:
    normalized_email = schema.email.strip().lower()
    existing_user = db.scalar(select(User).where(User.email == normalized_email))
    if existing_user is not None:
        raise EmailAlreadyExistsError()

    new_user = User(
        first_name=schema.first_name,
        last_name=schema.last_name,
        email=normalized_email,
        password_hash=hash_password(schema.password),
    )
    # Only staff can set these two. A public registration keeps the column defaults.
    if isinstance(schema, UserCreate):
        new_user.is_staff = schema.is_staff
        new_user.is_active = schema.is_active

    db.add(new_user)
    try:
        db.commit()
        db.refresh(new_user)
    except IntegrityError as e:
        db.rollback()
        raise EmailAlreadyExistsError() from e
    return new_user


def authenticate_user(db: Session, email: str, password: str) -> User:
    normalized_email = email.strip().lower()
    user = db.scalar(select(User).where(User.email == normalized_email))

    # Protect missing users and OAuth users lacking a password_hash from timing leaks
    if user is None or user.password_hash is None:
        verify_and_update_password(password, DUMMY_HASH)
        raise InvalidCredentialsError()

    is_valid, updated_hash = verify_and_update_password(password, user.password_hash)
    if not is_valid:
        raise InvalidCredentialsError()

    # Check account state only after password validation to prevent enumeration
    if not user.is_active or user.deleted_at is not None:
        raise InactiveUserError()

    user.last_login = datetime.now(UTC)
    if updated_hash is not None:
        user.password_hash = updated_hash

    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def _issue_token_pair(session: RefreshToken) -> tuple[str, str]:
    """Return a new (access, refresh) pair and store the refresh token in its session row. The caller commits."""
    access_token = create_access_token(session.user_id)
    refresh_token = create_refresh_token(session.user_id, session.id)

    session.token_hash = hash_refresh_token(refresh_token)
    session.expires_at = datetime.now(UTC) + timedelta(days=settings.refresh_token_expire_days)
    return access_token, refresh_token


def _revoke_refresh_tokens(db: Session, user_id: int) -> None:
    """Revoke all active refresh tokens of a user. The caller commits."""
    db.execute(
        update(RefreshToken)
        .where(RefreshToken.user_id == user_id, RefreshToken.revoked_at.is_(None))
        .values(revoked_at=datetime.now(UTC))
    )


def _start_session(db: Session, user_id: int) -> tuple[str, str]:
    """Add a session for the user and return its (access, refresh) pair. The caller commits."""
    # The token carries the row's id, so the row is flushed before its token exists.
    session = RefreshToken(user_id=user_id, token_hash="", expires_at=datetime.now(UTC))
    db.add(session)
    db.flush()
    return _issue_token_pair(session)


def logout(db: Session, user: User, refresh_token: str) -> None:
    payload = decode_token(refresh_token)
    if payload is None or payload.get("type") != "refresh" or not isinstance(payload.get("sid"), int):
        return
    session = db.scalar(select(RefreshToken).where(RefreshToken.id == payload["sid"], RefreshToken.user_id == user.id))

    if session is None or session.revoked_at is not None:
        return

    session.revoked_at = datetime.now(UTC)
    db.commit()


def login_user(db: Session, email: str, password: str) -> tuple[User, str, str]:
    user = authenticate_user(db, email=email, password=password)
    now = datetime.now(UTC)
    db.execute(delete(RefreshToken).where(RefreshToken.user_id == user.id, RefreshToken.expires_at <= now))

    access_token, refresh_token = _start_session(db, user.id)
    db.commit()

    return user, access_token, refresh_token


def refresh_access_token(db: Session, user: User, refresh_token: str) -> tuple[str, str]:
    """Rotate the refresh token of one of the user's sessions and return a new (access, refresh) pair."""
    error = UnauthorizedError("Invalid or expired refresh token.")

    payload = decode_token(refresh_token)
    if payload is None or payload.get("type") != "refresh" or not isinstance(payload.get("sid"), int):
        raise error

    # The row lock stops two concurrent requests from using the same token twice.
    session = db.scalar(
        select(RefreshToken).where(RefreshToken.id == payload["sid"], RefreshToken.user_id == user.id).with_for_update()
    )
    if session is None or session.revoked_at is not None or session.expires_at <= datetime.now(UTC):
        raise error

    if session.token_hash != hash_refresh_token(refresh_token):
        # An older token of this session came back, so it was probably copied: end every session of the user.
        _revoke_refresh_tokens(db, user.id)
        db.commit()
        raise error

    new_pair = _issue_token_pair(session)
    db.commit()

    return new_pair


def change_password(db: Session, user: User, schema: PasswordChange) -> tuple[str, str]:
    """Store the new password, end every session and return the (access, refresh) pair of a new one."""
    current_hash = user.password_hash or DUMMY_HASH
    is_valid, _ = verify_and_update_password(schema.current_password, current_hash)
    if not is_valid or user.password_hash is None:
        raise IncorrectPasswordError()

    if schema.current_password == schema.new_password:
        raise PasswordReuseError()

    user.password_hash = hash_password(schema.new_password)
    db.add(user)
    _revoke_refresh_tokens(db, user.id)
    new_pair = _start_session(db, user.id)
    db.commit()

    return new_pair


def ensure_superuser(db: Session, email: str, password: str, name: str) -> User:
    """Idempotently ensure an admin account exists in the database."""
    normalized_email = email.strip().lower()
    user = db.scalar(select(User).where(User.email == normalized_email))
    if user is not None:
        modified = False
        if not user.is_staff:
            user.is_staff = True
            modified = True
        if modified:
            db.add(user)
            db.commit()
        return user

    new_user = User(
        first_name=name,
        last_name=name,
        email=normalized_email,
        password_hash=hash_password(password),
        is_staff=True,
    )
    db.add(new_user)
    try:
        db.commit()
        db.refresh(new_user)
        return new_user
    except IntegrityError:
        db.rollback()
        existing = db.scalar(select(User).where(User.email == normalized_email))
        if existing is not None:
            return existing
        raise


def get_users(db: Session) -> list[User]:
    return list(db.scalars(select(User).where(User.deleted_at.is_(None))).all())


def get_user(db: Session, user_id: int) -> User:
    user = db.scalar(select(User).where(User.id == user_id, User.deleted_at.is_(None)))
    if user is None:
        raise NotFoundError()
    return user


def _anonymize_user(db: Session, user: User) -> None:
    """Soft-delete and anonymize the user and end their sessions."""
    uid = str(uuid.uuid4())

    # 1. Soft-delete and anonymize user
    user.is_active = False
    user.deleted_at = datetime.now(UTC)
    user.first_name = uid
    user.last_name = uid
    user.email = f"{uid}@{User.ANONYMIZE_EMAIL_DOMAIN}"
    user.password_hash = None

    # 2. Revoke all active refresh tokens
    _revoke_refresh_tokens(db, user.id)

    db.commit()


def delete_user(db: Session, actor: User, user_id: int) -> None:
    """Delete another user, active or deactivated. For staff."""
    if actor.id == user_id:
        raise ForbiddenError("You cannot delete your own account.")

    user = db.get(User, user_id)
    if user is None or user.deleted_at is not None:
        raise NotFoundError("User not found.")

    _anonymize_user(db, user)


def delete_own_account(db: Session, user: User, schema: AccountDelete) -> None:
    """Delete the logged-in user's account. Staff accounts can't be deleted this way."""
    if user.is_staff:
        raise ForbiddenError("Staff users cannot delete their own account.")

    is_valid, _ = verify_and_update_password(schema.current_password, user.password_hash or DUMMY_HASH)
    if not is_valid or user.password_hash is None:
        raise IncorrectPasswordError()

    _anonymize_user(db, user)


def update_profile(db: Session, user: User, schema: ProfileUpdate) -> User:
    for field, value in schema.model_dump(exclude_unset=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user


def update_user(db: Session, actor: User, user_id: int, schema: UserUpdate) -> User:
    user = get_user(db, user_id)

    # Only the fields the client sent. Sent values are already validated and normalized.
    changes = schema.model_dump(exclude_unset=True)

    if user.id == actor.id and ("is_active" in changes or "is_staff" in changes):
        raise ForbiddenError("You cannot change your own active or staff status.")

    if "email" in changes:
        email_taken = db.scalar(select(User.id).where(User.email == changes["email"], User.id != user.id))
        if email_taken is not None:
            raise EmailAlreadyExistsError()

    for field, value in changes.items():
        setattr(user, field, value)

    if changes.get("is_active") is False:
        # Access tokens expire within 5 minutes and get_current_user rejects inactive users on each request.
        _revoke_refresh_tokens(db, user.id)

    db.add(user)
    try:
        db.commit()
    except IntegrityError as e:
        db.rollback()
        raise EmailAlreadyExistsError() from e
    db.refresh(user)
    return user
