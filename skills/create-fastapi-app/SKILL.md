---
name: create-fastapi-app
description: Adds one app (feature module) to an existing FastAPI project laid out as config/, apps/ and core/, with model, schemas, services, router, API examples, tests, migration and wiring. Use when the user asks to add a resource, entity, module, endpoint group or CRUD to the backend, such as "add invoices to the API", even if they don't say "app". Not for creating a new project (create-fastapi-project) or for changing an app that exists (change-project-feature).
---

# Create a FastAPI app

In the commands below, `<skill-dir>` is the folder that holds this skill's `SKILL.md`.

## Ask first

Reuse answers a calling skill already has. Otherwise ask for what is missing:

1. **App name:** lowercase with underscores, such as `masterdata`.
2. **Model name:** one row, in PascalCase, such as `Category`. Give the plural too if it is irregular.
3. **Other fields** besides `name`, with which are required, unique or choices.
4. **Who can use it**, only if the project has login (`apps/accounts/` exists): staff only, every signed-in user sharing the rows, or each user with their own rows. With a page in the frontend, this is the same answer as who can see the page.

If `apps/<app>/` exists, stop and say so: adding to it is a `change-project-feature` job. Show the user the files you will create and the shared files you will touch, and wait for approval unless a calling skill already has it.

The endpoints are always `/api/<app>/<resources>`, such as `/api/masterdata/categories`, also when the app and the resource share a name. The table is `<app>_<model>`.

## The CRUD template

`assets/crud/` is a complete app with a `name` field: list, create, update, delete and tests. `scripts/crud.py` fills in the names. Run from the project root, with the variant and then `common`:

```bash
python3 <skill-dir>/scripts/crud.py <skill-dir>/assets/crud/<variant> . <app> <Model> --set BACKEND_DIR=<dir>
python3 <skill-dir>/scripts/crud.py <skill-dir>/assets/crud/common . <app> <Model> --set BACKEND_DIR=<dir>
```

| Project | Rows | Variants, in this order |
| -- | -- | -- |
| Without login | anyone | `plain` |
| With login | owned by a user | `owned` |
| With login | shared by signed-in users | `shared`, then `plain`. The files `shared` wrote are reported as kept, which is expected. |
| With login | staff only | `staff`, then `plain`. The same applies. |

`<dir>` is where `config/` and `apps/` live, `backend` or `.`. Add `--plural <Plural>` for an irregular plural. An app that is not CRUD is written by hand, following the same layout.

## Steps

1. Read `references/application.md`, then the project's `docs/backend/` and one existing app, if there is one. The project's conventions win over this skill.
2. Generate from the template. In a project whose layout differs, write the app by hand with the template as the reference.
3. Add the other fields to the model, schemas, service, examples and tests. The template only has `name`.
4. Check the wiring: router, tags and model imports in `config/main.py`; models in `alembic/env.py`; error classes in `core/api_exceptions.py`; examples in `tests/core/test_api_examples.py`. Insert above the `# [marker]` lines and leave the markers.
5. Create the migration with the `db-migration` skill, unless a calling skill creates it later.
6. Run `make backend/fmt` and `make backend/check`. The targets run in Docker and start the database themselves. Use `host=1` only when Docker can't do the job or the user asks, warn them first, and activate the project's Python environment so `uv` creates no local `.venv`.
7. Update the docs that describe what changed: `docs/backend/application.md`, and `docs/product.md` in the users' words, replacing its starter text. When the frontend feature is added too, write that once.
8. If the stack can run, call the new endpoints once, with two users when rows are owned, then stop what you started.

## Standards for the code

Write as a software architect would: thin router, rules in services, constraints in the database, one responsibility per module, imports that point one way, no cycles between apps, errors and tests from the start, the framework's own features before custom code, and no speculative abstractions.

Write documentation as a person would: plain, specific, accurate, no filler, one line per paragraph. Use the `human-writing` skill when it is installed.
