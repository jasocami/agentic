from datetime import UTC, datetime, timedelta
import hashlib
from typing import Any, Literal
from uuid import uuid4

import jwt
from pwdlib import PasswordHash

from config.settings import settings


# Argon2id with the library's recommended cost parameters.
password_hasher = PasswordHash.recommended()

# Precomputed dummy hash generated once at module import.
# Verifying against this string during failed user lookups equalizes response
# latency, mitigating timing-based user enumeration attacks.
DUMMY_HASH: str = password_hasher.hash("dummy-password-for-timing-mitigation")

TokenType = Literal["access", "refresh"]


def hash_password(plain_password: str) -> str:
    """
    Hash a plaintext password using Argon2id.
    """
    return password_hasher.hash(plain_password)


def verify_and_update_password(plain_password: str, password_hash: str) -> tuple[bool, str | None]:
    """
    Verify a password against an existing hash.
    Returns:
        tuple[bool, str | None]: (is_valid, upgraded_hash).
        If the password is valid but was hashed with older cost parameters,
        upgraded_hash will contain a new hash generated with current parameters.
    """
    is_valid, updated_hash = password_hasher.verify_and_update(plain_password, password_hash)
    return is_valid, updated_hash


def verify_password(password: str, password_hash: str) -> bool:
    """
    Return True if the password matches the hash.
    Raises UnknownHashError if the hash is not recognized.
    """
    return password_hasher.verify(password, password_hash)


def _create_token(user_id: int, token_type: TokenType, expires_delta: timedelta, **claims: Any) -> str:
    now = datetime.now(UTC)
    payload: dict[str, Any] = {
        "sub": str(user_id),
        "type": token_type,
        "iat": int(now.timestamp()),
        "exp": int((now + expires_delta).timestamp()),
        "jti": str(uuid4()),
        **claims,
    }
    return jwt.encode(
        payload,
        settings.jwt_secret_key.get_secret_value(),
        algorithm=settings.jwt_algorithm,
    )


def create_access_token(user_id: int) -> str:
    """Create a short-lived signed JWT access token."""
    return _create_token(
        user_id=user_id,
        token_type="access",
        expires_delta=timedelta(minutes=settings.access_token_expire_minutes),
    )


def create_refresh_token(user_id: int, session_id: int) -> str:
    """Create a signed JWT refresh token for a session, the `sid` claim."""
    return _create_token(
        user_id=user_id,
        token_type="refresh",
        expires_delta=timedelta(days=settings.refresh_token_expire_days),
        sid=session_id,
    )


def decode_token(token: str, *, verify_exp: bool = True) -> dict[str, Any] | None:
    """Decode and verify a JWT using the configured fixed algorithm. Returns None if invalid or expired."""
    try:
        return jwt.decode(
            token,
            settings.jwt_secret_key.get_secret_value(),
            algorithms=[settings.jwt_algorithm],
            options={"require": ["sub", "type", "iat", "exp", "jti"], "verify_exp": verify_exp},
        )
    except jwt.PyJWTError:
        return None


def hash_refresh_token(token: str) -> str:
    """Return the hex SHA-256 digest of a refresh token for database storage."""
    return hashlib.sha256(token.encode("utf-8")).hexdigest()
