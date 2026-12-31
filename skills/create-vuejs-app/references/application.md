# Writing a feature

## Data flow

A view loads data into its own `ref` and passes it to components as props or `v-model`. A component may call its feature's `api/` for the rows it edits: it updates the list only after the request succeeds, and keeps the dialog open with the API's message when it fails. Use a Pinia store only for state that several pages share.

Every page that loads data handles three states: loading, failed (with a retry) and empty. Errors are shown with `v-alert` and `errorMessage(error)`.

## Types and API calls

Types in `types/<name>.types.ts` match the backend's schemas, so read the API definition first: in FastAPI, the app's `schemas.py` and `router.py`, or `/openapi.json`. Field names stay as the API sends them. Use `resource<Item, Values>(path)` for list, create, update and delete, and `get`, `post` and the other client functions for the rest. Never call `fetch` directly.

If the endpoint does not exist, add `api/<name>.dummy.ts` with rows shaped as the API would return them, and tell the user.

## Components

Use `BaseCard`, `BaseDialog`, `RowActions` and `ConfirmDeleteDialog` from `shared/`. Code a second feature needs moves to `shared/`. When the project has login, `SKILL.md` says how a page's place in the menu and who can see it are set.

## Forms beyond a name

The example has one text field. For more, keep the same dialog and state flow and add:

- A type per feature in `types/`, in place of the shared `NamedItem`.
- `v-select` for fixed choices, with `{ title, value }` pairs that map the API's values to labels, reused in the table.
- `v-textarea` for long text, with the backend's length limit as a rule and a `counter`.
- Optional text sent as `null` when blank.

## Tests

Mount views with the app's Vuetify instance and mock the feature's API with `vi.spyOn`. Cover loading the rows, a failed load, and each rule the page adds.

Dialogs render outside the wrapper. Mount with `attachTo: document.body`, find fields and buttons through `findAllComponents` or `document`, and call `flushPromises` after a submit.
