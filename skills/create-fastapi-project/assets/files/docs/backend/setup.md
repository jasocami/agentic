# Backend setup

The backend runs in Docker: `make up` starts everything, and the `make backend/*` targets run tests, linters and migrations in the `backend` container. Your machine is the second option, for when Docker can't do the job or you want the tools next to your editor.

## Dependencies

uv manages the dependencies. They are declared in `pyproject.toml` and pinned in the committed `uv.lock`. `make backend/add p="<package>"` adds one, which needs approval first. Then run `make build`. Never use pip, venv or `requirements.txt`.

## On your machine

__ENV_NOTE__

Add `host=1` to a backend target to run it with `uv` in that environment, for example `make backend/test host=1`. Activate the environment first, or `uv` creates a local `.venv`. `make backend/dev` runs the API with reload.

This needs a `.env` file (copy `.env.example`), a running database (`make db/up`) and `127.0.0.1 db` in your hosts file, so the same database URL works inside and outside Docker.

The API docs are at http://localhost:8000/docs.
