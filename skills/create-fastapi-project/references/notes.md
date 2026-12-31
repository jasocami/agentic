# Template notes

## Markers

Shared files have comment markers such as `# [routers]`. Other skills insert their lines above a marker with `kit.py`, so keep the markers. In a project without them, wire by hand.

| File | Markers |
| -- | -- |
| `config/main.py` | `model-imports`, `imports`, `lifespan`, `tags`, `listeners`, `routers` |
| `config/settings.py`, `.env.example` | `settings`, `env` |
| `alembic/env.py` | `model-imports` |
| `core/api_exceptions.py` | `errors` |
| `tests/conftest.py` | `imports`, `constants`, `fixtures` |
| `tests/core/test_api_examples.py` | `example-imports`, `examples` |
| `tests/test_import_rules.py` | `entry-points`, `rules` |
| `infra/docker-compose.yaml` | `services`, `volumes`, `top-level` |
| `Makefile` | `env-files`, `targets` |
| `docs/README.md`, `docs/rules.md`, `AGENTS.md` | `read-before`, `pages`, `rules`, `stack` |

## Common problems

- **Empty migration:** the app's models are not imported in `alembic/env.py`.
- **Relationship fails to resolve:** a model named in a string relationship is not imported before mappers configure.
- **The image build fails on `uv sync --frozen`:** `uv.lock` is missing or older than `pyproject.toml`. Run `uv lock`.
- **Tests stop at once:** `TEST_DATABASE_URL` is missing or equals `DATABASE_URL`.
- **PostgreSQL does not rerun `init.sql`:** it runs only when the `pg_data` volume is new.
- **Ports 5432, 8000, 8080 or 5051 are taken:** another project is running. Ask before stopping it.
- **`docker compose run backend <command>` never ends:** the entrypoint migrates and starts the server, ignoring the command. Add `--entrypoint ""` before the service name, as the make targets do.
