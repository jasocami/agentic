# FastAPI backend

In the commands below, `<skill-dir>` is the folder that holds the `add-project-login` `SKILL.md`.

`<dir>` is where `config/` and `apps/` live, `backend` or `.`. Run from the project root.

1. Copy and wire:

    ```bash
    python3 <skill-dir>/scripts/kit.py <skill-dir>/assets/backend/fastapi . \
      --set SLUG=<slug> --set TITLE="<title>" --set BACKEND_DIR=<dir>
    ```

    It adds `apps/accounts/`, `core/security.py`, the tests, `docs/security/security.md` and the wiring above the `# [marker]` lines. If it lists blocks it could not place, read the block in `assets/backend/fastapi/blocks/` (the file name is `<path>@<marker>`) and put the same lines where they belong.

2. Add the packages from the project root, then rebuild the image. If the Makefile has no `backend/add`, use the project's own way of adding a dependency, in Docker when it has one.

    ```bash
    make backend/add p='"pwdlib[argon2]" pyjwt "pydantic[email]"'
    make build
    ```

3. `<dir>/.env` is the user's file, so say what you are adding. Append the new keys from `.env.example`, with `JWT_SECRET_KEY` set to the output of `python -c "import secrets; print(secrets.token_urlsafe(48))"`. Let the user choose the `ADMIN_*` values. `ADMIN_EMAIL` must be a valid address: reserved domains such as `.invalid` or `.test` are rejected.

4. Create the migration with the `db-migration` skill, unless a calling skill creates it later.

5. Run `make backend/fmt` and `make backend/check`. They run in Docker. Use `host=1` only when Docker can't do the job, and warn the user first.

## Things to check in an existing project

- Routes that must require login take `CurrentUser` or `CurrentStaffUser` from `apps.accounts.dependencies`.
- Tests that call those routes need `token_for(make_user())`, from `tests/conftest.py`.
- If another app's model has a string relationship to `User`, or `User` gets one to it, both models must be imported in `create_superuser.py` too.
