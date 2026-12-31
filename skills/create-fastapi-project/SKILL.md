---
name: create-fastapi-project
description: Creates a ready-to-run FastAPI backend with SQLAlchemy, Alembic, PostgreSQL, Docker Compose, pytest, ruff and mypy, laid out as config/, apps/ and core/. Use when the user wants to start, scaffold or set up a new FastAPI backend or API project, or add a backend to a repository that has none, even if they only say "new API" or "new Python backend". Not for adding a feature to an existing FastAPI project (create-fastapi-app does that).
---

# Create a FastAPI project

Creates the backend only: structure, shared code, tooling, Docker and the test setup. It has no apps and no login. `create-fastapi-app` adds apps and `add-project-login` adds login.

In the commands below, `<skill-dir>` is the folder that holds this skill's `SKILL.md`.

## Ask first

Reuse answers a calling skill already has. Otherwise ask for what is missing:

1. **Project name**, if there is no project yet. From it: `SLUG` (lowercase with hyphens), `DB` (lowercase with underscores) and `TITLE` (as people write it).
2. **Location.** If there is no `backend/` folder, ask whether the backend goes in `backend/` or directly in the current folder. That is `BACKEND_DIR`: `backend` or `.`.
3. **Python environment** for running on their machine. The project runs in Docker, and this is the second option. Ask which environment it uses, and whether to use `~/.uv-venvs` with the `uv-venv`, `uv-activate` and `uv-deactivate` shell helpers. If yes, check they exist (`bash -ic 'type uv-venv uv-activate'`), stop if they don't, and never create a local `.venv`. If no, use what the user names.

If this skill creates the root files, check that the name is free first: `docker ps -a` and `docker volume ls`, each with `--filter label=com.docker.compose.project=<slug>`, must list nothing. Otherwise Compose would attach the new project to the other one's containers and database, so ask for another name.

Never overwrite an existing file without asking. The copy script keeps existing files and lists them: tell the user which ones it kept and check that they still fit.

## Steps

1. Get current versions. Do not reuse numbers from memory or from another project.

    ```bash
    python3 <skill-dir>/scripts/latest_versions.py
    ```

2. Copy the templates from the project root. Skip the `assets/base` command if `start-project-scaffold` already ran it:

    ```bash
    python3 <skill-dir>/scripts/kit.py <skill-dir>/assets/base . --set SLUG=<slug> --set TITLE="<title>"
    python3 <skill-dir>/scripts/kit.py <skill-dir>/assets . --set SLUG=<slug> --set DB=<db> --set TITLE="<title>" --set BACKEND_DIR=<dir> --set ENV_NOTE="<one sentence on the chosen environment and how to activate it>" <version arguments from step 1>
    ```

3. Copy `.env.example` to `.env` in the backend folder, and `infra/.db.env.example` to `infra/.db.env`.
4. Add the dependencies from the project root. This runs `uv` in a container, resolves the newest releases and writes `uv.lock`, which the image build needs.

    ```bash
    make backend/add p='alembic "fastapi[standard]" "psycopg[binary]" pydantic-settings sqlalchemy'
    make backend/add p="--dev httpx mypy pytest ruff"
    ```

5. Verify: `make build`, then `make backend/check`.

Run everything in Docker. Use `host=1` only when Docker can't do the job or the user asks, and warn them first: it runs on their machine, in the environment the project records, which must be activated.

If a new release breaks a template or two packages do not fit together, fix the code for the new release. If that is not possible, tell the user and propose a version limit, with the reason written next to it.

## Standards for the code

Write as a software architect would: clear layers (router, service, model), one responsibility per module, imports that point one way, errors and tests handled from the start, the framework's own features before custom code, and no speculative abstractions.

Any documentation you write reads as a person would write it: plain, specific, accurate, no filler, one line per paragraph. Use the `human-writing` skill when it is installed.

## Read when needed

- `references/notes.md`: how the templates are wired and what commonly goes wrong. Read it before changing a template or wiring something by hand.
