from collections.abc import Callable

from fastapi import status
from fastapi.testclient import TestClient

from apps.accounts.models import User
from config.main import app


def _auth(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def test_items_need_a_login(client: TestClient) -> None:
    assert client.get(app.url_path_for("items-list")).status_code == status.HTTP_401_UNAUTHORIZED


def test_a_user_sees_and_changes_only_their_own_items(
    client: TestClient, make_user: Callable[..., User], token_for: Callable[[User], str]
) -> None:
    owner, other = _auth(token_for(make_user())), _auth(token_for(make_user()))
    created = client.post(app.url_path_for("items-create"), json={"name": "Mine"}, headers=owner)
    assert created.status_code == status.HTTP_201_CREATED
    item_url = app.url_path_for("items-update", item_id=created.json()["id"])

    assert client.get(app.url_path_for("items-list"), headers=other).json() == []
    assert client.patch(item_url, json={"name": "Taken"}, headers=other).status_code == status.HTTP_404_NOT_FOUND
    assert client.delete(item_url, headers=other).status_code == status.HTTP_404_NOT_FOUND
    assert client.delete(item_url, headers=owner).status_code == status.HTTP_204_NO_CONTENT
