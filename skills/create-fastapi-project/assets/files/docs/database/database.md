# Database

The data is in PostgreSQL, run by the `db` service and stored in the `pg_data` volume. There are two databases: `__DB__` for the application and `__DB___test` for tests.

## Tables

Table names are `<app>_<model>` in snake case. You don't set the name: `Base` in `core/database.py` derives it from the model's module path. The columns `id`, `created_at` and `updated_at` come from `AppModel`.

`Base.metadata` has a naming convention for keys, indexes and checks. A check constraint must be given a name.

## Conventions

- A `StrEnum` column is stored as text with `StrEnumType` from `core/types.py`, not as a native PostgreSQL enum, because changing a native enum needs a type migration. The API schema validates the value.
- Names that differ only in capitals are the same name: add a unique index on `lower(name)`.
- Foreign keys do not cascade by default, so the database refuses to delete a row that others point to. Add `ondelete` only when another behavior is wanted.

## Validation

| Layer | What it checks |
| -- | -- |
| Frontend form | Required fields and lengths, as the API does. |
| API | Pydantic schemas: types and limits. |
| Service | Rules that need data, such as two records belonging to the same owner. |
| Database | Constraints declared with SQLAlchemy, the last safety net. |
