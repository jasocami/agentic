import pytest
from sqlalchemy.orm import Session
from fastapi import status

from config.main import app


def _auth(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def test_me_returns_the_last_login(client, token_for, make_user):
    token = token_for(make_user())

    response = client.get(app.url_path_for("accounts-me"), headers=_auth(token))

    assert response.status_code == status.HTTP_200_OK
    assert response.json()["last_login"] is not None


def test_user_changes_their_own_name(client, token_for, make_user):
    token = token_for(make_user())

    response = client.patch(
        app.url_path_for("accounts-update-me"), json={"first_name": "  Augusta  "}, headers=_auth(token)
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.json()["first_name"] == "Augusta"
    assert response.json()["last_name"] == "Test"


@pytest.mark.parametrize("value", ["", "   ", None])
def test_blank_name_is_saved_as_empty(client, token_for, make_user, value):
    token = token_for(make_user())

    response = client.patch(app.url_path_for("accounts-update-me"), json={"last_name": value}, headers=_auth(token))

    assert response.status_code == status.HTTP_200_OK
    assert response.json()["last_name"] is None


@pytest.mark.parametrize("body", [{"is_staff": True}, {"email": "other@example.com"}, {"first_name": "a" * 65}])
def test_rejects_other_fields_and_long_names(db: Session, client, token_for, make_user, body):
    user = make_user()
    token = token_for(user)

    response = client.patch(app.url_path_for("accounts-update-me"), json=body, headers=_auth(token))

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT
    db.refresh(user)
    assert (user.is_staff, user.email, user.first_name) == (False, "user1@example.com", "User1")


def test_needs_a_login(client):
    response = client.patch(app.url_path_for("accounts-update-me"), json={"first_name": "Augusta"})

    assert response.status_code == status.HTTP_401_UNAUTHORIZED
