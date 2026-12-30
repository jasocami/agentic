---
name: commit
description: Stage, group, and commit local Git changes using Conventional Commits with strict branch protection, user approval gates, and zero AI attribution.
---

# Commit Workflow

Use this skill whenever the user invokes `commit` or asks to commit local changes.

## Core Safety Rules

- **No AI attribution:** Never add a `Co-Authored-By: Claude` trailer (or any AI attribution) to commit messages.
- **Never push to protected branches:** Never push directly to `main`, `master`, `develop`, or any `release/*` branch.
- **Use the correct Git identity:** Do not alter global Git `user.name` or `user.email` settings unless explicitly instructed.
- **Tags are opt-in only:** Never create or push Git tags unless the user explicitly mentions tagging. If requested, list existing tags (`git tag --sort=-creatordate | head -n 10`), inspect project conventions, and ask the user which tag to apply before executing.

## Step 1: Inspect Repository State & Conventions

1. Check for project-specific commit or branching conventions in:
   - `CLAUDE.md`
   - `AGENTS.md`
   - `.claude/CLAUDE.md`
2. Inspect the current branch and working tree:
   ```bash
   git branch --show-current
   git status
   git diff
   git diff --cached
   ```
   *(Note: If there are no changes in the working tree or index, inform the user and stop.)*

## Step 2: Branch Verification & Creation

Check the current branch name from `git branch --show-current`:

- **If on a protected branch (`main`, `master`, `develop`, or `release/*`):**
  1. Do not commit directly to this branch.
  2. Propose a new working branch following project conventions (or `<type>/<short-kebab-summary>` if none exist) and ask for approval before creating it:
     ```
     You are currently on protected branch `<current-branch>`.
     Proposed new branch: `<proposed-branch-name>`

     Create and switch to this branch? yes/no
     ```
  3. Wait for the user's response. Once approved, run `git checkout -b <proposed-branch-name>`.

- **If on any other branch (e.g., an existing feature/fix branch):**
  1. Ask the user whether to continue committing to the current branch or create a new one:
     ```
     Current branch: `<current-branch>`
     Continue committing to `<current-branch>`, or create a new branch? (continue / new branch name)
     ```
  2. Wait for the user's response before proceeding.

## Step 3: Analyze & Group Changes

1. **Respect pre-staged files:** If the user already staged files (`git diff --cached` is non-empty), treat the staged files as **Group 1** first. Group any remaining unstaged/untracked changes into subsequent logical groups.
2. **Logical grouping:** Group files that represent **one logical change**:
   - Files implementing a single feature together
   - Files fixing a single bug together
   - Related configuration changes
   - Test files paired with their corresponding implementation files
   - Documentation updates caused by a code change go in the same commit as that code, not in a separate `docs` commit
   - Isolated refactoring separate from feature or fix work
3. **Overview:** If there is more than one group, display a numbered summary list of all planned commit groups so the user has a quick overview before reviewing them one by one.

## Step 4: Propose Each Commit & Wait for Approval

For each group (one at a time), present the proposal using this exact template:

```
# Branch:
<target-branch-name> (new branch / existing branch)

# Files:
- path/to/file-one.ext
- path/to/file-two.ext

# Changes
[Single-line summary of what these changes do]

# Commit message
<type>(<optional scope>): <lowercase imperative description>

[optional body - only if needed for complex changes, explaining WHY]

Approve? yes/no
```

### Conventional Commit Rules
- **Types:** `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`
- **Breaking changes:** Add `!` after type/scope (e.g., `feat(api)!: ...`) and include a `BREAKING CHANGE:` footer if needed.
- **Formatting:** Concise, imperative mood, lowercase description, no trailing period. Focus on *why* the change was made rather than diff stats.

## Step 5: Execute & Repeat

- **If `yes`:**
  1. If any unrelated files are currently staged that do not belong to this group, unstage them (`git reset`) first so only the approved files are committed.
  2. Stage and commit only the listed files:
     ```bash
     git add path/to/file-one.ext path/to/file-two.ext
     git commit -m "<subject>" [-m "<body>"]
     ```
  3. Proceed to the next group and repeat Step 4.
- **If `no` or feedback is given:**
  - Adjust the file grouping, branch name, or commit message based on the user's feedback and re-propose using the exact same template.

## Step 6: Offer to Push

Once all changes are committed, ask:

```
All changes committed. Would you like to push `<branch-name>` to origin?
```

- Only push if the user confirms (`yes`), and never push to `main`, `master`, `develop`, or `release/*`.
- If the user explicitly asked to apply a release tag, show existing tags (`git tag --sort=-creatordate | head -n 10`), confirm the exact tag name with the user, and push only that tag after approval.