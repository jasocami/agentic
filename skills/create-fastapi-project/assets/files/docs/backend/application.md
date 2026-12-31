# Backend applications

An app is one folder in `apps/` that owns one feature. Its endpoints are under `/api/<app>/<resources>`, such as `/api/masterdata/categories`, and its route names follow the same parts: `masterdata-categories-list`.

## Files

| File | Required | What it holds |
| -- | -- | -- |
| `__init__.py` | yes | Marks the folder as a package. Kept empty. |
| `models.py` | yes | SQLAlchemy tables, following the [data rules](../rules.md#data). |
| `schemas.py` | yes | What the API receives and returns, with separate `Create`, `Update` and `Read` schemas. |
| `router.py` | yes | Thin endpoints: validate, call a service, declare `response_model` and error responses. |
| `services.py` | yes | Business logic. Raises `AppError` subclasses, never `HTTPException`. |
| `examples.py` | yes, if a route has a body | Named [API examples](api.md#api-examples). |
| `dependencies.py` | no | FastAPI `Depends` functions, such as permission checks. |
| `queries.py` | no | `select` statements used in more than one place. |
| `constants.py` | no | `StrEnum` choices shared by models and schemas. |
| `listeners.py` | no | SQLAlchemy ORM event listeners. |

## Add an app

1. `make backend/createapp name=<name>` creates the empty files.
2. Fill them in. New error codes go in `core/api_exceptions.py`.
3. Include the router in `config/main.py`, add its tag to `tags_metadata`, and register any listeners there.
4. Import its models in `config/main.py` if another app refers to them by name, and always in `alembic/env.py`.
5. Register its examples in `tests/core/test_api_examples.py` and add tests in `tests/<name>/`.
6. Create a [migration](../database/migrations.md), read it, then apply it.
