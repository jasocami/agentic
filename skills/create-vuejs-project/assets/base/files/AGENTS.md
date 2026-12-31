# AGENTS.md

This file tells coding agents how to work in the __TITLE__ repo. The project's facts and rules are in `docs/`. Before a change, read [docs/README.md](docs/README.md), which says what else to read, and [docs/rules.md](docs/rules.md), which applies to every change.

## Stack

<!-- [stack] -->

## Working rules

- Plan before you code. For anything beyond a small snippet, write a short plan (objective, approach, files, docs, verification) and wait for explicit approval. Answer questions with answers, not code.
- Make the smallest change that works. No unrelated refactors, renames, reformatting or new dependencies without approval.
- Write code as a software architect would: clear layers, one responsibility per module, dependencies that point one way, security and tests from the start, and no speculative abstractions.
- Use what the frameworks already provide first, and name the mechanism you chose.
- Update every doc that describes the behavior you change, in the same change. The index in `docs/README.md` lists them all.
- Write documentation as a person would: plain, specific and accurate, with no filler. Use the `human-writing` skill when it is installed.
- Before you commit, run the check targets for what you changed (see `docs/architecture/makefile.md`). Report what you verified, and say which checks you could not run.
<!-- [working-rules] -->

## Git and GitHub

Commit format and versioning are in `docs/architecture/git-and-releases.md`.

- Never merge a PR, and never push to `main`, `develop` or any `release/*` branch. Push to a working branch, give the author the PR link, and stop.
- Do not create tags, releases or version bumps unless the task asks for them.
- Never credit an AI tool in a commit or pull request: no `Co-Authored-By` line and no "Generated with" line.
- Commit with the Git identity set for this repository, and do not change global Git settings.
- Resolve a conflict only on the pull request's own branch.
