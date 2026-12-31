from collections.abc import Callable

import pytest

from fastapi import status
from fastapi.testclient import TestClient

from apps.accounts.models import User
from config.main import app


@pytest.fixture(autouse=True)
def signed_in(client: TestClient, staff_user: User, token_for: Callable[[User], str]) -> None:
    client.headers["Authorization"] = f"Bearer {token_for(staff_user)}"


def test_create_rename_and_delete(client: TestClient) -> None:
    created = client.post(app.url_path_for("__APP_SLUG__-__MANY_SLUG__-create"), json={"name": "  First  "})
    assert created.status_code == status.HTTP_201_CREATED
    assert created.json()["name"] == "First"
    url = app.url_path_for("__APP_SLUG__-__MANY_SLUG__-update", __ONE___id=created.json()["id"])

    assert client.patch(url, json={"name": "Second"}).json()["name"] == "Second"
    assert [row["name"] for row in client.get(app.url_path_for("__APP_SLUG__-__MANY_SLUG__-list")).json()] == ["Second"]

    assert client.delete(url).status_code == status.HTTP_204_NO_CONTENT
    assert client.delete(url).status_code == status.HTTP_404_NOT_FOUND


def test_names_differing_only_in_capitals_conflict(client: TestClient) -> None:
    client.post(app.url_path_for("__APP_SLUG__-__MANY_SLUG__-create"), json={"name": "Sample"})

    response = client.post(app.url_path_for("__APP_SLUG__-__MANY_SLUG__-create"), json={"name": "SAMPLE"})

    assert response.status_code == status.HTTP_409_CONFLICT
    assert response.json()["code"] == "__ONE___name_exists"


def test___MANY___need_a_login(client: TestClient) -> None:
    del client.headers["Authorization"]

    response = client.get(app.url_path_for("__APP_SLUG__-__MANY_SLUG__-list"))

    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test___MANY___are_for_staff_only(
    client: TestClient, make_user: Callable[..., User], token_for: Callable[[User], str]
) -> None:
    client.headers["Authorization"] = f"Bearer {token_for(make_user())}"

    response = client.get(app.url_path_for("__APP_SLUG__-__MANY_SLUG__-list"))

    assert response.status_code == status.HTTP_403_FORBIDDEN
