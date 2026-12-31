# Backend tests

The tests use pytest and FastAPI's `TestClient`. Run them with `make backend/test`, or with `make backend/check` along with lint and type checks. Both run in the `backend` container, and `host=1` runs them on your machine.

## Layout

```text
tests/
├── conftest.py            # shared fixtures
├── config/                # CORS and routing
├── core/                  # errors and API examples
├── <app>/                 # tests mirror apps/
└── test_import_rules.py   # the import rules
```

## Test database

The tests need a running PostgreSQL and `TEST_DATABASE_URL`. The run stops if it is missing or equals `DATABASE_URL`, because the tests drop all tables at the end.

The tables are created once per run from the models, not from the migrations. Each test runs inside a transaction that is rolled back, so tests don't see each other's data.

## Writing tests

The `db` fixture gives a session on the test database, and `client` a `TestClient` that uses it without running the app's startup code. Build URLs from [route names](api.md#route-names), and compare status codes with the constants of `fastapi.status`, not with numbers.
