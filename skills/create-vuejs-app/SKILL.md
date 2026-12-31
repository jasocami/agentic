---
name: create-vuejs-app
description: Adds one feature (pages, components, API calls, types, route, menu entry and tests) to an existing Vue and Vuetify project with src/features/. Use when the user asks to add a page, screen, view, section or UI for something in the frontend, such as "add an invoices page", even if they don't say "feature". Not for creating a new project (create-vuejs-project) or for changing a feature that exists (change-feature).
---

# Create a Vue feature

In the commands below, `<skill-dir>` is the folder that holds this skill's `SKILL.md`.

## Ask first

Reuse answers a calling skill already has. Otherwise ask for what is missing: the **feature name** (the same as the backend app), and the **pages** and what each does. If `src/features/<name>/` exists, stop and say so. Show the user the files you will create and the shared files you will touch, and wait for approval unless a calling skill already has it.

## The example feature

`assets/items/` is a complete feature for the backend's `items` app. It works with and without login. Copy it as it is when the user wants the example, from the project root:

```bash
python3 <skill-dir>/scripts/kit.py <skill-dir>/assets/items . --set FRONTEND_DIR=<dir>
```

`<dir>` is where `package.json` lives, `frontend` or `.`. For any other feature, read the example and write yours the same way: do not copy it and then rename.

## Steps for another feature

1. Read `references/application.md`, then the project's `docs/frontend/` and one existing feature. The project's conventions win over this skill.
2. If a backend app with that name exists, take the types and endpoints from its API definition.
3. Create what the feature needs out of `views/`, `components/`, `api/`, `stores/`, `composables/`, `types/` and `utils/`. No empty folders.
4. Attach it: a route in `src/router/index.ts` under the layout route (under `admin` for staff pages) and an entry in `MENU` in `layouts/components/NavigationDrawer.vue`. Insert above the `[marker]` lines and leave the markers. Add only what is missing.
5. Add tests in `__tests__/` folders.
6. Run `make web/fmt` and `make web/check`.
7. Update the docs that describe what changed: `docs/frontend/application.md`, and `docs/product.md` in the users' words, replacing its starter text. If the backend app already described the feature there, add only what is new.
8. If the stack can run, open the new page once, then stop what you started.

## Standards for the code

Write as a software architect would: views assemble, components render, `api/` talks to the backend, shared state only in stores, one responsibility per module, loading and error states handled, Vuetify's own components before custom ones, and no speculative abstractions.

Write documentation as a person would: plain, specific, accurate, no filler, one line per paragraph. Use the `human-writing` skill when it is installed.
