from collections.abc import Callable
from datetime import UTC, datetime, timedelta

import pytest
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from apps.accounts.models import RefreshToken, User
from config.main import app
from config.settings import settings
from core.security import create_access_token, create_refresh_token, hash_refresh_token


def call_refresh(client: TestClient, access_token: str, refresh_token: str):
    return client.post(
        app.url_path_for("auth-refresh"),
        json={"refresh_token": refresh_token},
        headers={"Authorization": f"Bearer {access_token}"},
    )


def stored_token(db: Session, token: str) -> RefreshToken:
    row = db.scalar(select(RefreshToken).where(RefreshToken.token_hash == hash_refresh_token(token)))
    assert row is not None
    db.refresh(row)
    return row


def session_rows(db: Session, user: User) -> list[RefreshToken]:
    return list(db.scalars(select(RefreshToken).where(RefreshToken.user_id == user.id)))


def test_refresh_returns_a_new_pair_and_keeps_one_row(db: Session, client, make_user, login) -> None:
    user = make_user()
    tokens = login(user)

    response = call_refresh(client, tokens["access_token"], tokens["refresh_token"])

    assert response.status_code == status.HTTP_200_OK, response.text
    body = response.json()
    assert set(body) == {"access_token", "refresh_token", "token_type"}
    assert body["refresh_token"] != tokens["refresh_token"]
    assert len(session_rows(db, user)) == 1
    assert stored_token(db, body["refresh_token"]).revoked_at is None
    assert call_refresh(client, body["access_token"], body["refresh_token"]).status_code == status.HTTP_200_OK


def test_expired_access_token_is_accepted_only_by_refresh(client, make_user, login, monkeypatch) -> None:
    user = make_user()
    tokens = login(user)
    monkeypatch.setattr(settings, "access_token_expire_minutes", -1)
    expired = create_access_token(user.id)

    me = client.get(app.url_path_for("accounts-me"), headers={"Authorization": f"Bearer {expired}"})

    assert me.status_code == status.HTTP_401_UNAUTHORIZED
    assert call_refresh(client, expired, tokens["refresh_token"]).status_code == status.HTTP_200_OK


def test_missing_access_token_returns_401(client, make_user, login) -> None:
    tokens = login(make_user())

    response = client.post(app.url_path_for("auth-refresh"), json={"refresh_token": tokens["refresh_token"]})

    assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.parametrize(
    "bad_token",
    [
        lambda user: "not-a-token",
        lambda user: create_access_token(user.id),
        lambda user: create_refresh_token(user.id, session_id=0),  # valid signature, but no stored row
    ],
    ids=["garbage", "access-token", "not-stored"],
)
def test_invalid_refresh_token_returns_401(client, make_user, login, bad_token: Callable[[User], str]) -> None:
    user = make_user()
    tokens = login(user)

    assert call_refresh(client, tokens["access_token"], bad_token(user)).status_code == status.HTTP_401_UNAUTHORIZED


def test_another_users_refresh_token_is_rejected_and_stays_valid(client, make_user, login) -> None:
    owner = login(make_user())
    other = login(make_user())

    assert (
        call_refresh(client, other["access_token"], owner["refresh_token"]).status_code == status.HTTP_401_UNAUTHORIZED
    )
    assert call_refresh(client, owner["access_token"], owner["refresh_token"]).status_code == status.HTTP_200_OK


def test_reusing_a_token_revokes_every_session_of_the_user(client, make_user, login) -> None:
    user = make_user()
    first = login(user)
    second = login(user)
    rotated = call_refresh(client, first["access_token"], first["refresh_token"]).json()

    reuse = call_refresh(client, first["access_token"], first["refresh_token"])

    assert reuse.status_code == status.HTTP_401_UNAUTHORIZED
    assert (
        call_refresh(client, rotated["access_token"], rotated["refresh_token"]).status_code
        == status.HTTP_401_UNAUTHORIZED
    )
    assert (
        call_refresh(client, second["access_token"], second["refresh_token"]).status_code
        == status.HTTP_401_UNAUTHORIZED
    )


def test_expired_row_returns_401(db: Session, client, make_user, login) -> None:
    tokens = login(make_user())
    stored_token(db, tokens["refresh_token"]).expires_at = datetime.now(UTC) - timedelta(seconds=1)
    db.commit()

    assert (
        call_refresh(client, tokens["access_token"], tokens["refresh_token"]).status_code
        == status.HTTP_401_UNAUTHORIZED
    )


def test_login_deletes_the_users_expired_rows(db: Session, make_user, login) -> None:
    user = make_user()
    old = login(user)
    stored_token(db, old["refresh_token"]).expires_at = datetime.now(UTC) - timedelta(seconds=1)
    db.commit()

    new = login(user)

    assert [row.token_hash for row in session_rows(db, user)] == [hash_refresh_token(new["refresh_token"])]


def test_inactive_user_cannot_refresh(db: Session, client, make_user, login) -> None:
    user = make_user()
    tokens = login(user)
    user.is_active = False
    db.commit()

    assert (
        call_refresh(client, tokens["access_token"], tokens["refresh_token"]).status_code
        == status.HTTP_401_UNAUTHORIZED
    )
