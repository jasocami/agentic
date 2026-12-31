from fastapi import status
from fastapi.testclient import TestClient

from config.main import app

# Not used as a context manager, so the lifespan does not run.
client = TestClient(app)


def test_framework_errors_use_the_common_shape() -> None:
    response = client.get("/api/does-not-exist")

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"code": "http_404", "message": "Not Found"}
