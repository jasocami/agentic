# Writing an app

## Contents

- Layers
- Schemas and examples
- Data that belongs to a user
- Optional files
- Tests

## Layers

`router.py` validates and calls `services.py`, which holds the rules and talks to `models.py`. Endpoints stay thin. Services raise `AppError` subclasses, so they stay independent of FastAPI, and each new error code is a subclass in `core/api_exceptions.py`.

Every route sets a `name`, a `summary`, a `response_model` (or `response_model=None` with 204) and the errors it can return through `error_responses`. The app's `router` has the prefix `/<app>` and includes one router per resource, with the prefix `/<resources>`. Route names are `<app>-<resources>-<action>`.

Uniqueness and similar rules live in the database as constraints. The service catches `IntegrityError`, rolls back and raises the matching error.

## Schemas and examples

`Create` requires what a new row needs. `Update` makes every field optional and rejects explicit `null` for columns that cannot be null; the service applies `model_dump(exclude_unset=True)`. `Read` uses `from_attributes=True`.

Every body gets a set in `examples.py`, named after the schema (`INVOICE_CREATE`, `INVOICE_UPDATE`, `INVOICE_READ`, `INVOICE_LIST`), and a line in `EXAMPLES_BY_SCHEMA`. An enum field needs one example per value.

## Data that belongs to a user

When the project has login, ask whether the resource belongs to a user. If it does: an `owner_id` foreign key to `accounts_user.id`, every query filtered by `current_user.id`, another user's row answered with 404 and not 403, unique names per owner, and a test that shows one user cannot read or change another's row. The related records a row points to must belong to the same owner: check it in the service.

## Optional files

Add `dependencies.py`, `queries.py`, `constants.py` or `listeners.py` only when there is something to put in them: a permission check used by routes, a `select` used twice, choices shared by model and schema, or behavior that must happen on any ORM write.

## Tests

In `tests/<app>/`: the success path of each route, each error it declares, validation limits, and owner isolation. Build URLs with `app.url_path_for` and compare with `fastapi.status` constants.
