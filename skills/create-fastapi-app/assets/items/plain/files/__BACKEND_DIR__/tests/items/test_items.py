from fastapi import status
from fastapi.testclient import TestClient

from config.main import app


def test_create_rename_and_delete(client: TestClient) -> None:
    created = client.post(app.url_path_for("items-create"), json={"name": "  First  "})
    assert created.status_code == status.HTTP_201_CREATED
    assert created.json()["name"] == "First"
    item_url = app.url_path_for("items-update", item_id=created.json()["id"])

    assert client.patch(item_url, json={"name": "Second"}).json()["name"] == "Second"
    assert [item["name"] for item in client.get(app.url_path_for("items-list")).json()] == ["Second"]

    assert client.delete(item_url).status_code == status.HTTP_204_NO_CONTENT
    assert client.delete(item_url).status_code == status.HTTP_404_NOT_FOUND


def test_names_differing_only_in_capitals_conflict(client: TestClient) -> None:
    client.post(app.url_path_for("items-create"), json={"name": "Item"})

    response = client.post(app.url_path_for("items-create"), json={"name": "ITEM"})

    assert response.status_code == status.HTTP_409_CONFLICT
    assert response.json()["code"] == "item_name_exists"
