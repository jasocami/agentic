---
name: create-vuejs-project
description: Creates a ready-to-run Vue 3 frontend with TypeScript, Vite, Vuetify, Pinia, Vue Router, Vitest, ESLint and Docker, including the layout, shared components and API client. Use when the user wants to start, scaffold or set up a new Vue or Vuetify app, or add a frontend to a repository that has none, even if they only say "new web app" or "new UI". Not for adding a page or feature to an existing Vue project (create-vuejs-app does that).
---

# Create a Vue project

Creates the frontend only: tooling, layout, router, shared components, API client and the test setup. It has one placeholder home page and no login. `create-vuejs-app` adds features and `add-project-login` adds login.

In the commands below, `<skill-dir>` is the folder that holds this skill's `SKILL.md`.

## Ask first

Reuse answers a calling skill already has. Otherwise ask for what is missing:

1. **Project name**, if there is no project yet. From it: `SLUG` (lowercase with hyphens) and `TITLE` (as people write it).
2. **Location.** If there is no `frontend/` folder, ask whether the frontend goes in `frontend/` or directly in the current folder. That is `FRONTEND_DIR`: `frontend` or `.`.

If this skill creates the root files, check that the name is free first: `docker ps -a` and `docker volume ls`, each with `--filter label=com.docker.compose.project=<slug>`, must list nothing. Otherwise Compose would attach the new project to the other one's containers and database, so ask for another name.

Never overwrite an existing file without asking. The copy script keeps existing files and lists them: tell the user which ones it kept and check that they still fit.

## Steps

Node is not needed on the user's machine. Everything runs in containers.

1. Get current versions. Do not reuse numbers from memory or from another project.

    ```bash
    python3 <skill-dir>/scripts/latest_versions.py
    ```

2. Copy the templates from the project root. Skip the `assets/base` command if `start-project-scaffold` already ran it:

    ```bash
    python3 <skill-dir>/scripts/kit.py <skill-dir>/assets/base . --set SLUG=<slug> --set TITLE="<title>"
    python3 <skill-dir>/scripts/kit.py <skill-dir>/assets . --set SLUG=<slug> --set TITLE="<title>" --set FRONTEND_DIR=<dir> <version arguments from step 1>
    ```

3. Copy `.env.example` to `.env` in the frontend folder.
4. Add the dependencies. This resolves the newest releases and writes `pnpm-lock.yaml`, which the image build needs.

    ```bash
    sh <skill-dir>/scripts/add_dependencies.sh <dir> <node major> <pnpm version>
    ```

5. Verify from the project root: `make build`, `make web/check`, `make web/audit`, then `make web/build`. Tell the user what `web/audit` reports, and ask before changing a version to fix it.

`add_dependencies.sh` limits `typescript` and `sass-embedded`, with the reasons written there. When you run it, check whether those reasons still hold and tell the user if a limit can go.

If a new release breaks a template or two packages do not fit together, fix the code or config for the new release. If that is not possible, tell the user and propose a version limit, with the reason written next to it. `pnpm` may refuse to run a package's install script: allow it in `pnpm-workspace.yaml` only after checking why it is needed, and tell the user.

## Standards for the code

Write as a software architect would: views assemble, components render, `api/` talks to the backend, stores hold only shared state. One responsibility per module, imports that point one way, loading and error states handled, Vuetify's own components before custom ones, and no speculative abstractions.

Any documentation you write reads as a person would write it: plain, specific, accurate, no filler, one line per paragraph. Use the `human-writing` skill when it is installed.

## Read when needed

- `references/notes.md`: the markers other skills write to and common problems.
