# Alembic

## Commands

Run migrations in Docker first. Projects with these make targets, from the project root:

| Step | Command |
| -- | -- |
| Generate | `make backend/makemigrations m="what changed"` |
| Apply | `make backend/migrate` |
| Current revision and history | `make backend/showmigrations` |
| Roll back one step | `docker compose <flags> run --rm --user "$(id -u):$(id -g)" --entrypoint "" backend alembic downgrade -1` |

`<flags>` are the `--env-file` and `-f` arguments the Makefile passes to Compose. `make -n backend/migrate` prints the full command. Without make targets, run the same `alembic` commands in the project's backend container.

Run on the user's machine only when Docker can't do the job or the user asks: add `host=1` to the targets, or use `uv run alembic ...` from the backend folder. Warn them first, activate the environment the project records so `uv` creates no local `.venv`, and start the database with `make db/up`.

## Traps

- **Empty migration:** the new models are not imported in `alembic/env.py`.
- **Not detected:** views, triggers, functions, and renames. Changes to check constraints and server defaults are often missed.
- **Views** are written by hand with `op.execute`, and need a downgrade that drops them.
- **Custom column types** must render as their base type. `env.py` does this for `StrEnumType` in `render_item`. A migration must not import application code.
- **Constraint names** come from the naming convention on `Base.metadata`. A check constraint needs an explicit name.
- **Data changes** go in their own migration, written with `op.execute` or SQLAlchemy Core, never with the application's models, which will change later.
- **One history:** if `alembic heads` shows two, rebase the newer revision onto the other by editing its `down_revision`, only if it has not run anywhere.
