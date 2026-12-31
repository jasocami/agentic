from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from apps.accounts.models import RefreshToken, User
from config.main import app
from core.security import hash_refresh_token


def call_logout(client: TestClient, access_token: str, refresh_token: str):
    return client.post(
        app.url_path_for("auth-logout"),
        json={"refresh_token": refresh_token},
        headers={"Authorization": f"Bearer {access_token}"},
    )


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


def test_simple_logout(db: Session, client, make_user, login) -> None:
    user = make_user()
    tokens = login(user)

    assert len(list(filter(lambda x: x.revoked_at is None, session_rows(db, user)))) > 0

    response = call_logout(client, tokens["access_token"], tokens["refresh_token"])

    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert len(list(filter(lambda x: x.revoked_at is None, session_rows(db, user)))) == 0


def test_logout_revokes_only_the_current_session(client, make_user, login) -> None:
    user = make_user()
    current = login(user)
    other = login(user)

    response = call_logout(client, current["access_token"], current["refresh_token"])

    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert (
        call_refresh(client, current["access_token"], current["refresh_token"]).status_code
        == status.HTTP_401_UNAUTHORIZED
    )
    assert call_refresh(client, other["access_token"], other["refresh_token"]).status_code == status.HTTP_200_OK


def test_missing_access_token_returns_401(client, make_user, login) -> None:
    tokens = login(make_user())

    response = client.post(app.url_path_for("auth-logout"), json={"refresh_token": tokens["refresh_token"]})

    assert response.status_code == status.HTTP_401_UNAUTHORIZED
