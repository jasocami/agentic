---
name: add-project-login
description: Adds users and login to a web project's code - registration, login, JWT access and rotating refresh tokens, password change, profile, staff user management and permission dependencies, in the backend, the frontend or both. Use when the user wants authentication, sign up, sign in, user accounts, sessions, roles for staff or protected pages, even if they only say "people should log in". Not for projects that already have an accounts app (use change-project-feature), or for accounts on a server, hosting provider or third-party service.
---

# Add project login

What gets built, whatever the stack, is in `references/contract.md`. Read it first.

## Ask first

Reuse answers a calling skill already has. Otherwise ask, in one message:

1. **Sides:** backend, frontend or both. Look at the project and confirm.
2. **Variations:** does this project need anything different from the contract? Extra user fields, no public registration, other roles, other token lifetimes. Apply only what the user describes.
3. **Existing data**, if the project already has apps: does their data belong to users? If so, those apps need an `owner_id` and a filter on every query, which is a `change-project-feature` job after this one. Say that until then their routes stay open.

If `apps/accounts/` or `src/features/accounts/` exists on a side, stop for that side and say so. Show the files you will create, the shared files you will touch and the packages you will add, and wait for approval unless a calling skill already has it.

## Steps

For each side, read the reference for its stack and follow it:

| The project has | Read |
| -- | -- |
| FastAPI (`config/main.py`, `apps/`) | `references/backend-fastapi.md` |
| Vue (`src/features/`) | `references/frontend-vuejs.md` |

Do the backend first, because the frontend calls it. For another stack, say that this skill has no templates for it yet, then build from `references/contract.md` only if the user agrees.

After both sides: describe accounts in `docs/product.md` in the users' words, apply any variation, then check what you claim. Run the check targets, and when the app can start, register a user and log in.

## Standards

Login code is written as a software architect would write it: the server decides every permission, secrets come from the environment with no default, and the framework's own features come before custom code. Documentation reads as a person wrote it: plain, specific and accurate, one line per paragraph. Use the `human-writing` skill when it is installed.
