# API

How routes are defined, what they return and how their examples are written. The interactive docs are at http://localhost:8000/docs (Swagger UI) and http://localhost:8000/redoc.

## Routing

- Each app has an `APIRouter` in `router.py`, registered by hand in `config/main.py`. An app with several resources declares one router for each and includes them in a single `router`.
- Every endpoint is under `/api`, which `config/main.py` adds with one parent router. The interactive docs are not under it.

### Route names

A route sets `name` as `<place>-<route>`, such as `items-list`. The place is the router's prefix, with `-` between its parts. Build URLs with `app.url_path_for("items-list")` instead of typing the path.

## Responses

- Every route that returns a body declares a `response_model`, or a return type that FastAPI uses as one.
- `core/api_schema_fields.py` holds the field types that schemas share. Use `FormattedDatetime` for datetimes the API returns: `YYYY-MM-DDTHH:MM:SS`, with no time zone offset.
- Requests send foreign keys as IDs. Responses return the related object with its `id` and `name`.

## Errors

- Services and dependencies raise `AppError` subclasses from `core/api_exceptions.py`, not `HTTPException`. That keeps services independent of FastAPI.
- The handlers are in `core/api_error_handlers.py`, registered in `config/main.py`.
- Error responses are JSON `{"code": "<snake_case>", "message": "<text>"}`. Framework errors, such as an unknown route, use `http_<status>`.
- The API docs list only the errors a route declares, with `error_responses`.

## API examples

Every request body and every success response with a body has named examples in the API docs, kept in the app's `examples.py`. An example set is a dict: the key is the name, the value holds a `summary` and the JSON `value`. List endpoints use a list as the `value`.

- A request body uses `Body(openapi_examples=examples.ITEM_CREATE)` on the parameter.
- A response uses `responses={**response_examples(201, examples.ITEM_READ), **error_responses(ConflictError)}`. The status must match the route's `status_code`.
- Values follow the API, not the Python types. An enum field gets one example per value in every body that has it. Passwords and tokens are obviously fake.

Register each set in `EXAMPLES_BY_SCHEMA` in `tests/core/test_api_examples.py`, with its schema and whether the value is a list. The tests fail when an example no longer fits its schema, when a body has no examples, or when a route links another schema's examples. Keep examples out of `schemas.py`.
