---
name: start-project-scaffold
description: Creates a new project from nothing - a folder with Docker Compose infrastructure, docs, README, Makefile and git files, then a backend and a frontend, optionally login, and a first app under the names you choose. Use when the user wants to start, create, bootstrap or scaffold a new project, app or repository, even if they only say "I want to build a new app". Not for adding to an existing project.
---

# Start a project

In the commands below, `<skill-dir>` is the folder that holds this skill's `SKILL.md`.

## Ask first

Ask only for what the request does not say, in one message:

1. **Project name.** From it: `SLUG` (lowercase with hyphens, also the folder name), `DB` (lowercase with underscores) and `TITLE`.
2. **Location.** The project goes in a new `<SLUG>/` folder inside the current folder, or in the current folder itself if it is empty and already named for the project. Confirm which.
3. **Backend:** yes or no, and which technology. Offer only those with a file in `references/stack-*.md`. Today: FastAPI.
4. **Frontend:** yes or no, and which. Today: Vue.
5. **Users and login:** yes or no. If yes, does it need any variation of the standard accounts? Apply only what the user describes. Ask for the local admin email too (default `admin@example.com`, with a generated password that you report).
6. **First app and model**, such as `masterdata` and `Category`, or none. Say it can be skipped. With one, ask where its page goes in the menu (on its own, in Admin or in a new group; default: on its own, before Admin) and, with login, who can use it: staff only, every signed-in user sharing the rows, or each user with their own rows.
7. With a FastAPI backend: **which Python environment** for running on their machine, and whether to use `~/.uv-venvs` with the `uv-venv` and `uv-activate` helpers. The project runs in Docker, and this is the second option.

Then show the plan (folders, skills you will call, commands that download packages or run on the user's machine) and wait for approval. That approval covers the skills you call.

If the folder exists and is not empty, say what is in it and ask before writing anything.

## Check the name is free

Docker Compose names containers and volumes after the project. A new project with a name in use would attach to the other project's database. Run both commands with the chosen `SLUG`:

```bash
docker ps -a --filter label=com.docker.compose.project=<slug> --format '{{.Names}}'
docker volume ls --filter label=com.docker.compose.project=<slug> --format '{{.Name}}'
```

If either prints anything, stop, show it, and ask for another name. Never remove it yourself. If Docker is not running, ask the user to start it.

## Steps

1. Create the folder, `git init` it, and copy the root files from inside it:

    ```bash
    python3 <skill-dir>/scripts/kit.py <skill-dir>/assets/base . --set SLUG=<slug> --set TITLE="<title>"
    python3 <skill-dir>/scripts/kit.py <skill-dir>/assets . --set SLUG=<slug> --set TITLE="<title>"
    ```

2. For each chosen side, read `references/stack-<technology>.md` and call the skills it lists. Pass the answers so nothing is asked twice. Read only the files for the chosen stacks.
3. Verify what exists, in this order: `make build`, `make backend/check`, `make web/check`, `make web/audit`, `make web/build`, then `make up`, check http://localhost:8000/api/health and http://localhost:8080, register and log in if there is login, call the first app's endpoints if there is one, and `make down`. Everything runs in Docker.
4. Report what was created, what passed, and the first-run steps in `README.md`. Do not commit unless asked.

A project without a backend has no `db`, `backend` or `adminer` service and no `backend/` targets. Without login there is no trace of it.

## Standards

Code is written as a software architect would write it, and documentation as a person would: plain, specific and accurate, with no filler. Use the `human-writing` skill when it is installed. Fill `docs/product.md` only with what the user has told you: leave the starter text otherwise.
