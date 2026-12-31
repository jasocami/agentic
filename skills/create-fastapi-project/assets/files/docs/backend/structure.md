# Backend structure

The backend is laid out as `config/`, `apps/` and `core/`. It serves JSON only.

## Tree

```text
config/
├── main.py            # creates FastAPI(), registers routers, listeners and error handlers
└── settings.py        # reads the environment variables
apps/                  # one folder per feature
core/                  # shared infrastructure that no single app owns
alembic/               # one migration history for every app
scripts/startapp.sh    # used by make backend/createapp
tests/                 # mirrors apps/
entrypoint.sh          # runs migrations, then starts the API
```

## Naming

- App folders are lowercase, with underscores and no hyphens.
- Each app uses the same file names: `models.py`, `schemas.py`, `router.py`, `services.py` and `examples.py`, plus `dependencies.py`, `queries.py`, `constants.py` and `listeners.py` when needed.
- Files in `core/` that are specific to the API start with `api_`.
- Code goes in `core/` when it is shared infrastructure that no single app owns.

## Imports

The backend folder is the import root, and ruff bans relative imports. The direction of imports is in the [rules](../rules.md#backend-code), and these details come on top:

- `config` is the only place that composes several apps.
- A cycle between apps is any path back: if app A imports app B, then B must not import A, directly or through another app.
- Cross-app relationships are declared with strings. For type hints, the other model may be imported under `if TYPE_CHECKING:`.
- A string relationship resolves only if the other model is imported before mappers configure, so `config/main.py` and `alembic/env.py` import the models.
- A script run as a command, never imported, is an entry point and may import every app. List it in `ENTRY_POINTS` in `tests/test_import_rules.py`.

`tests/test_import_rules.py` checks these rules, so a broken rule fails `make backend/test`.
