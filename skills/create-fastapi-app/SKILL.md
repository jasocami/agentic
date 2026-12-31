---
name: create-fastapi-app
description: Adds one app (feature module) to an existing FastAPI project laid out as config/, apps/ and core/, with model, schemas, services, router, API examples, tests, migration and wiring. Use when the user asks to add a resource, entity, module, endpoint group or CRUD to the backend, such as "add invoices to the API", even if they don't say "app". Not for creating a new project (create-fastapi-project) or for changing an app that exists (change-feature).
---

# Create a FastAPI app

In the commands below, `<skill-dir>` is the folder that holds this skill's `SKILL.md`.

## Ask first

Reuse answers a calling skill already has. Otherwise ask for what is missing:

1. **App name:** lowercase with underscores.
2. **Resources and fields**, with which are required, unique or choices.
3. **Ownership**, only if the project has login (`apps/accounts/` exists): does each row belong to a user?

If `apps/<name>/` exists, stop and say so. Show the user the files you will create and the shared files you will touch, and wait for approval unless a calling skill already has it.

## The example app

`assets/items/` is a complete CRUD app. `plain` is without login, `owned` filters every row by its owner. Copy it as it is when the user wants the example, from the project root:

```bash
python3 <skill-dir>/scripts/kit.py <skill-dir>/assets/items/<plain|owned> . --set BACKEND_DIR=<dir>
python3 <skill-dir>/scripts/kit.py <skill-dir>/assets/items/common . --set BACKEND_DIR=<dir>
```

`<dir>` is where `config/` and `apps/` live, `backend` or `.`. For any other app, read the example and write yours the same way: do not copy it and then rename.

## Steps for another app

1. Read `references/application.md`, then the project's `docs/backend/` and one existing app. The project's conventions win over this skill.
2. Create the files, with `make backend/createapp name=<name>` when the project has it: `__init__.py`, `models.py`, `schemas.py`, `router.py`, `services.py`, `examples.py`, plus optional files only when needed.
3. Attach the app: router, tags, listeners and model imports in `config/main.py`; models in `alembic/env.py`; error classes in `core/api_exceptions.py`; examples in `tests/core/test_api_examples.py`. Insert above the `# [marker]` lines and leave the markers. Add only what is missing.
4. Write tests in `tests/<name>/`.
5. Create the migration with the `db-migration` skill, unless a calling skill creates it later.
6. Run `make backend/fmt` and `make backend/check`. The targets run in Docker and start the database themselves. Use `host=1` only when Docker can't do the job or the user asks, warn them first, and activate the project's Python environment so `uv` creates no local `.venv`.
7. Update the docs that describe what changed: `docs/backend/application.md`, and `docs/product.md` in the users' words, replacing its starter text. When the frontend feature is added too, write that once.
8. If the stack can run, call the new endpoints once, with two users when rows are owned, then stop what you started.

## Standards for the code

Write as a software architect would: thin router, rules in services, constraints in the database, one responsibility per module, imports that point one way, no cycles between apps, errors and tests from the start, the framework's own features before custom code, and no speculative abstractions.

Write documentation as a person would: plain, specific, accurate, no filler, one line per paragraph. Use the `human-writing` skill when it is installed.
