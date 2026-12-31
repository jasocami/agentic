---
name: db-migration
description: Creates, reviews, applies and rolls back database migrations safely. Use whenever a model or database table changes, when the user says "migration", "makemigrations", "add a column", "rename a field" or "drop a table", or when another skill has changed models, even if the user doesn't mention migrations.
---

# Database migrations

## Find the tool

Look for `alembic.ini` (Alembic, read `references/alembic.md`). If there is no supported tool, say so and stop. Django will get its own reference file.

## Rules for any tool

1. **Read the generated migration before applying it.** Autogeneration guesses. A rename often appears as drop plus add, which loses the data.
2. **Never edit a migration that has already run** anywhere. Write a new one.
3. **Warn and wait** before anything that loses data or can fail on existing rows: dropping or renaming a column or table, narrowing a type, adding a `NOT NULL` column without a default, adding a unique constraint over data that may repeat. Say what would be lost and offer the safe way, such as add, copy, then drop in a later migration.
4. **Check that it rolls back:** upgrade, downgrade one step, upgrade again, on a local development database. Skip the downgrade if it would delete data the user wants to keep, and say so.
5. **Apply only** when the user asks or the calling skill's approved plan includes it. Never against a database that is not local development without asking. Check where the database URL points first.

## Steps

1. Change the models.
2. Apply pending migrations to the local database: autogeneration fails on a database that is behind.
3. Generate the migration with a short message that says what changed.
4. Read it against the rules above and fix it by hand where needed.
5. Upgrade, downgrade, upgrade.
6. Run the project's tests. Update the docs that describe the schema.
