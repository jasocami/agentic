---
name: create-vuejs-app
description: Adds one feature (pages, components, API calls, types, route, menu entry and tests) to an existing Vue and Vuetify project with src/features/. Use when the user asks to add a page, screen, view, section or UI for something in the frontend, such as "add an invoices page", even if they don't say "feature". Not for creating a new project (create-vuejs-project) or for changing a feature that exists (change-project-feature).
---

# Create a Vue feature

In the commands below, `<skill-dir>` is the folder that holds this skill's `SKILL.md`.

## Ask first

Reuse answers a calling skill already has. Otherwise ask for what is missing:

1. **App name** (the same as the backend app) and **model name**, such as `masterdata` and `Category`. Give the plural too if it is irregular.
2. **Pages** and what each does, if it is more than a list with add, edit and delete.
3. **Place in the menu**, whenever the user has not said. Read `MENU` first and list what is there:
    - On its own, in an existing group such as Admin, or in a new group (ask for its name).
    - At which position. The default is before Admin, or last inside a group.
4. **Who can see it**, only if the project has login: every signed-in user, or staff only. Ask wherever the page sits. Inside Admin, suggest staff only.

If `src/features/<app>/` exists, stop and say so: adding to it is a `change-project-feature` job. Show the user the files you will create and the shared files you will touch, and wait for approval unless a calling skill already has it.

## The CRUD template

`assets/crud/` is a list page with search, add, edit and delete for a `name` field, with tests. It works with and without login, and calls `/api/<app>/<resources>`. Its page is `/<resources>`. `scripts/crud.py` fills in the names, from the project root:

```bash
python3 <skill-dir>/scripts/crud.py <skill-dir>/assets/crud . <app> <Model> --set FRONTEND_DIR=<dir>
```

`<dir>` is where `package.json` lives, `frontend` or `.`. Add `--plural <Plural>` for an irregular plural. A feature that is not CRUD is written by hand, following the same layout.

## Steps

1. Read `references/application.md`, then the project's `docs/frontend/` and one existing feature, if there is one. The project's conventions win over this skill.
2. If the backend app exists, take the types and endpoints from its API definition.
3. Generate from the template, then add the other fields. In a project whose layout differs, write the feature by hand with the template as the reference.
4. Place the page. The template adds a route at `/<resources>` above `// [routes]`, and an entry above `// [menu]`: on its own, after the other features, before Admin. For anything else, move both by hand and leave the markers. See "Pages and the menu" below.
5. Add tests in `__tests__/` folders.
6. Run `make web/fmt` and `make web/check`.
7. Update the docs that describe what changed: `docs/frontend/application.md`, and `docs/product.md` in the users' words, replacing its starter text. If the backend app already described the feature there, add only what is new.
8. If the stack can run, open the new page once, then stop what you started.

## Pages and the menu

The address follows the menu: `/<resources>` on its own, `/<group>/<resources>` in a group. The API stays `/api/<app>/<resources>` wherever the page sits. Keep the route's `name`, which the menu entry uses. If the address is taken, use `/<app>/<resources>` and tell the user.

- **Existing group:** move the route into that path's `children` (for Admin, above `// [admin-routes]`) and the entry into the group's `children`.
- **New group:** add a route `{ path: '<group>', children: [...] }` under the layout route, and a `MENU` entry with `title`, `icon` and `children`, above `// [menu]`.
- **Staff only:** `staffOnly: true` on the menu entry, never on the group. Outside `admin`, add `meta: { requiresStaff: true }` to the route.
- **Open to every signed-in user, under `admin`:** no `staffOnly`, and `meta: { requiresStaff: false }` on the route.

The page's API must allow the same people: a staff-only page needs a staff-only API, because hiding a menu entry protects nothing. Add a guard test for who can open the page. In a project whose menu filters whole groups, change it so each entry is checked and an empty group is hidden.

## Standards for the code

Write as a software architect would: views assemble, components render, `api/` talks to the backend, shared state only in stores, one responsibility per module, loading and error states handled, Vuetify's own components before custom ones, and no speculative abstractions.

Write documentation as a person would: plain, specific, accurate, no filler, one line per paragraph. Use the `human-writing` skill when it is installed.
