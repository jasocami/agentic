from fastapi import status
from fastapi.testclient import TestClient

from config.main import app
from config.settings import settings

ORIGIN = settings.cors_origins[0]

# Not used as a context manager, so the lifespan (and its database access) does not run.
client = TestClient(app)


def test_preflight_allows_the_configured_origin() -> None:
    response = client.options(
        app.url_path_for("health"),
        headers={
            "Origin": ORIGIN,
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "authorization,content-type",
        },
    )

    assert response.status_code == status.HTTP_200_OK
    assert response.headers["access-control-allow-origin"] == ORIGIN


def test_preflight_rejects_other_origins() -> None:
    response = client.options(
        app.url_path_for("health"),
        headers={"Origin": "http://evil.example", "Access-Control-Request-Method": "GET"},
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "access-control-allow-origin" not in response.headers
