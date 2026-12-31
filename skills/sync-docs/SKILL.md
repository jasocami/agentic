---
name: sync-docs
description: Checks that the docs/ folder and README still match the code, finds broken links, stale facts and undocumented areas, and fixes or reorganizes pages after approval. Use when the user asks to update, check, audit, clean up or reorganize documentation, asks whether the docs are current, or after a large change, even if they just say "the docs are out of date".
---

# Sync the docs

In the commands below, `<skill-dir>` is the folder that holds this skill's `SKILL.md`.

## Check

1. Run the link check from the project root. It finds broken links and anchors, and pages missing from the index:

    ```bash
    python3 <skill-dir>/scripts/check_docs.py .
    ```

2. Compare facts with the code. Read the code for each claim instead of trusting the page:

    | Claim in the docs | Compare with |
    | -- | -- |
    | Environment variables | settings modules, `.env.example`, compose files |
    | Commands, including targets no page lists | `Makefile`, `package.json`, scripts |
    | Services and ports | compose files |
    | Endpoints, errors, permissions | routers, schemas, dependencies |
    | Folders, apps, features, pages | the tree and the router |
    | Rules | tests and linters that enforce them |

    Never read the values in real `.env` files.

3. Look for what has no page: an app, integration, job or service that nothing explains.

## Report, then edit

Report first, in a table: page, what is wrong or missing, the evidence in the code, and the proposed fix. Include moves and new pages. Where code and docs disagree and the code may be the bug, say so and ask. Change nothing until the user approves.

## Edit

Follow `references/structure.md` for where content goes. Keep what is still true and in the project's voice and language. Then run the link check again.

## Writing

Write as a person would: plain, specific and accurate, one line per paragraph, no filler. Use the `human-writing` skill when it is installed. Describe what the code does now. Plans belong in a planned-work page or the issue tracker, and only verified facts go in.
