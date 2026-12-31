import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import status

from apps.accounts.models import User
from config.main import app

NEW_USER = {"email": "new@example.com", "password": "secret-password", "repeat_password": "secret-password"}


def created_user(db: Session) -> User:
    user = db.scalar(select(User).where(User.email == NEW_USER["email"]))
    assert user is not None
    return user


def test_register_cannot_set_staff_or_active(db: Session, client) -> None:
    body = {**NEW_USER, "is_staff": True, "is_active": False}

    response = client.post(app.url_path_for("auth-register"), json=body)

    assert response.status_code == status.HTTP_201_CREATED, response.text
    assert created_user(db).is_staff is False
    assert created_user(db).is_active is True


def test_staff_create_saves_staff_and_active(db: Session, client, token_for, staff_user) -> None:
    response = client.post(
        app.url_path_for("accounts-create"),
        json={**NEW_USER, "is_staff": True, "is_active": False},
        headers={"Authorization": f"Bearer {token_for(staff_user)}"},
    )

    assert response.status_code == status.HTTP_201_CREATED, response.text
    assert created_user(db).is_staff is True
    assert created_user(db).is_active is False


@pytest.mark.parametrize("route", ["auth-register", "accounts-create"])
@pytest.mark.parametrize(
    "passwords",
    [
        {"repeat_password": "another-password"},
        {"password": "short", "repeat_password": "short"},
    ],
    ids=["mismatch", "too-short"],
)
def test_invalid_passwords_return_422(client, token_for, staff_user, route: str, passwords: dict[str, str]) -> None:
    response = client.post(
        app.url_path_for(route),
        json={**NEW_USER, **passwords},
        headers={"Authorization": f"Bearer {token_for(staff_user)}"},
    )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT


def test_only_staff_can_create_users(client, token_for, make_user) -> None:
    url = app.url_path_for("accounts-create")
    headers = {"Authorization": f"Bearer {token_for(make_user())}"}

    assert client.post(url, json=NEW_USER).status_code == status.HTTP_401_UNAUTHORIZED
    assert client.post(url, json=NEW_USER, headers=headers).status_code == status.HTTP_403_FORBIDDEN
