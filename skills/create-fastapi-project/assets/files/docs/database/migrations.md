# Migrations

The schema is managed with Alembic. The rules are in [rules](../rules.md#data).

- There is one setup in `alembic/` and one linear history for all apps.
- `alembic/env.py` imports the models of every app. A missing import gives an empty migration.
- The database URL comes from `config.settings`, not from `alembic.ini`.

| Command | What it does |
| -- | -- |
| `make backend/makemigrations m="what changed"` | Generates a migration from the models. |
| `make backend/migrate` | Applies the pending migrations. |
| `make backend/showmigrations` | Shows the current revision and the history. |

They run in the `backend` container. Add `host=1` to run them on your machine.

The `backend` container also applies pending migrations when it starts. Autogenerate does not detect views: write them by hand with `op.execute`, with a downgrade that drops them.
