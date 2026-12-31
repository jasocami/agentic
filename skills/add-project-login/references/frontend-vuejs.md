# Vue frontend

In the commands below, `<skill-dir>` is the folder that holds the `add-project-login` `SKILL.md`.

`<dir>` is where `package.json` lives, `frontend` or `.`. Run from the project root.

1. Copy and wire:

    ```bash
    python3 <skill-dir>/scripts/kit.py <skill-dir>/assets/frontend/vuejs . \
      --set SLUG=<slug> --set TITLE="<title>" --set FRONTEND_DIR=<dir>
    ```

    It adds `src/features/accounts/`, `router/types/router.types.ts`, the guard tests, `docs/frontend/accounts.md` and the wiring in `main.ts`, the router, the app bar and the menu. If it lists blocks it could not place, read the block in `assets/frontend/vuejs/blocks/` (the file name is `<path>@<marker>`) and put the same lines where they belong. Admin is the last menu entry: in a project without the `[admin-menu]` marker, add it at the end of `MENU`.

2. No new packages are needed. The pages use the shared components of the template (`BaseCard`, `BaseDialog`, `ConfirmDeleteDialog`, `RowActions`, `BooleanIcon`, `core/api/resource.ts`). In a project without them, add equivalents or ask.

3. Run `make web/fmt` and `make web/check`.

## Things to check in an existing project

- Pages under the layout now need a login. A public page belongs next to `/login`, outside the layout route.
- A test that mounts the whole app and opens a private page is now redirected to login. Sign in the test (store a token and mock `accountsApi.me`) or mount the component alone.
- Staff pages go under the `admin` route, above `// [admin-routes]`, and their menu entry under `Admin`.
