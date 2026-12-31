<!--
Title: <type>(<optional scope>): <what the PR does>
Example: feat(invoices): add the invoice endpoints
Delete these comments and any section or group that does not apply.
-->

## Summary
<!-- One to three sentences: what this PR does. For a release PR, name the branches: "Merges `develop` into `main`." -->

## Changes

### <Area> (`path/to/folder`)
<!--
One group per area, for example Authentication, Database and Migrations, Testing, Tooling or Documentation.
One bullet per change. Start with a short bold name, then say what changed and why it matters.
Put endpoints, files, settings and error codes in backticks.
-->
- **<Short name>:** <What changed.>

## Test Plan
<!-- One checkbox per check, with the command or endpoint to use. Tick only what you have run. -->
- [ ] Run `make backend/check` (`ruff`, `mypy`, `pytest`)
- [ ] Run `make web/check` (`oxlint`, `eslint`, `vue-tsc`, `vitest`)
- [ ] <Manual check and the expected result>
