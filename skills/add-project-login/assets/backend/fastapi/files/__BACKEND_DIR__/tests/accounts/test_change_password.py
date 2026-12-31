from typing import Any

from fastapi import status
from fastapi.testclient import TestClient
from pwdlib.hashers.argon2 import Argon2Hasher
from sqlalchemy.orm import Session

from config.main import app

PASSWORD = "correct horse battery staple"
NEW_PASSWORD = "staple battery horse correct"


def change_password(client: TestClient, tokens: dict[str, Any], current: str, new: str):
    return client.put(
        app.url_path_for("auth-change-password"),
        json={"current_password": current, "new_password": new},
        headers={"Authorization": f"Bearer {tokens['access_token']}"},
    )


def refresh(client: TestClient, tokens: dict[str, Any]):
    return client.post(
        app.url_path_for("auth-refresh"),
        json={"refresh_token": tokens["refresh_token"]},
        headers={"Authorization": f"Bearer {tokens['access_token']}"},
    )


def test_change_password_ends_old_sessions_and_starts_a_new_one(db: Session, client, make_user, login) -> None:
    user = make_user()
    first, second = login(user), login(user)

    response = change_password(client, first, PASSWORD, NEW_PASSWORD)

    assert response.status_code == status.HTTP_200_OK, response.text
    assert refresh(client, second).status_code == status.HTTP_401_UNAUTHORIZED
    assert refresh(client, first).status_code == status.HTTP_401_UNAUTHORIZED
    assert refresh(client, response.json()).status_code == status.HTTP_200_OK


def test_wrong_current_password_changes_nothing(db: Session, client, make_user, login) -> None:
    user = make_user()
    tokens = login(user)

    response = change_password(client, tokens, "wrong password", NEW_PASSWORD)

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.json()["code"] == "incorrect_password"
    assert refresh(client, tokens).status_code == status.HTTP_200_OK


def test_login_upgrades_an_old_password_hash(db: Session, make_user, login) -> None:
    user = make_user()
    old_hash = Argon2Hasher(time_cost=1, memory_cost=8192).hash(PASSWORD)
    user.password_hash = old_hash
    db.commit()

    login(user)

    db.refresh(user)
    assert user.password_hash != old_hash
