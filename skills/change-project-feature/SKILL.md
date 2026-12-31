---
name: change-project-feature
description: Changes a feature that already exists in a web project's code, through every layer it touches - database, migration, API, tests, UI and docs. Use when the user asks to add, rename, remove or change a field, rule, endpoint, column, form or behavior of something the project already has, such as "add a due date to invoices", even if they only mention one layer. Not for a new module (create-fastapi-app, create-vuejs-app).
---

# Change a project feature

The risk in a change is the layer that gets forgotten, so follow the feature through all of them before editing.

## Understand first

1. Read the project's rules and the docs for the area.
2. Find every place the feature lives. Search for the model, schema, endpoint and field names across backend, frontend, tests and docs. Read `references/<technology>.md` for the chain of each side: `fastapi.md`, `vuejs.md`. For another stack, trace the same chain by reading its code.
3. Run the check targets once before editing, so you know what already failed.
4. Ask what the request leaves open: required or optional, default for existing rows, allowed values, who may see or change it, and whether old clients must keep working.

## Plan and get approval

List the files to change and the behavior before and after. Call out, in plain words:

- **Data loss:** a dropped or retyped column, or a rename that a migration tool would turn into drop and add.
- **Broken contract:** a removed or renamed field, a new required input, a changed status code.
- **Existing rows** that break a new constraint.

Wait for approval. If the change turns out larger than planned, stop and say so.

## Make the change

1. Backend first, from storage outward, then the frontend.
2. Use the `db-migration` skill for any schema change.
3. Change the tests with the behavior. Add a test for the new rule, including what must be rejected. A test that fails because behavior changed on purpose is updated; one that fails otherwise is a bug.
4. Remove what the change made unused.
5. Run the check targets for each side. They run in Docker. Run something on the user's machine only when Docker can't do it, and warn them first. After a rename or removal, search once more for the old names. After an addition, search for a sibling field and confirm every place that lists it has the new one too.
6. Update the docs that describe the feature, then run `sync-docs` if it is installed and the change was wide.

Report what changed, what was verified, and what a person still has to do, such as running the migration on another environment.

## Standards

Make the smallest change that does the job properly, in the layer that owns it: rules in services, constraints in the database, display in components. Docs read as a person wrote them: plain, specific and accurate. Use the `human-writing` skill when it is installed.
