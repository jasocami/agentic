from config.main import app


def test_every_endpoint_is_under_api() -> None:
    paths = app.openapi()["paths"]

    assert paths
    assert [path for path in paths if not path.startswith("/api/")] == []
