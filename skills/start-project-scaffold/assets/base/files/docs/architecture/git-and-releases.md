# Git and releases

## Git hooks

The hooks are in `.githooks/`. Point git at them once after cloning: `git config core.hooksPath .githooks`.

## Commits

Use [Conventional Commits](https://www.conventionalcommits.org). The `commit-msg` hook checks the first line: `<type>(<optional scope>): <description of 1 to 72 characters>`. The types are `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore` and `revert`.

## Pull requests

GitHub fills a new pull request from `.github/pull_request_template.md`. Tick only what you have run.

## Versioning

- The root `VERSION` file is authoritative. It is `1.0.0` until the first release.
- `CHANGELOG.md` for the first release is written on release day. From the next version on, it is updated in the same change as the feature.
- Do not create tags, releases or version bumps unless a task asks for them.
