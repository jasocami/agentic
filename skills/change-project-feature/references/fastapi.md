# The chain in a FastAPI backend

| Layer | Where | Check |
| -- | -- | -- |
| Storage | `apps/<app>/models.py` | Type, null, default, constraints, indexes. |
| Migration | `alembic/versions/` | A new one. Never edit one that ran. |
| API shape | `apps/<app>/schemas.py` | Create, update and read schemas each decide separately. |
| Rules | `apps/<app>/services.py`, `queries.py` | Validation that needs the database, ownership filters. |
| Routes | `apps/<app>/router.py` | Parameters, status codes, `error_responses`. |
| Errors | `core/api_exceptions.py` | A new `error_code` for a new failure. |
| Examples | `apps/<app>/examples.py` | The registry test validates them against the schemas. |
| Side effects | `listeners.py`, other apps | Search for imports of the model. |
| Tests | `tests/<app>/`, `tests/conftest.py` | Fixtures that build the object need the new required field. |

## Cases that need care

- **New required column on a table with rows:** add it with a `server_default`, or as nullable, fill it, then make it required.
- **Rename:** autogenerate writes drop plus add. Replace it with `op.alter_column(..., new_column_name=...)`.
- **Making rows belong to a user:** add `owner_id` nullable, ask who owns the existing rows, fill it, make it required, scope unique constraints to the owner, filter every query, and test that one user gets 404 on another's row.

Run `make backend/fmt` and `make backend/check`.
