---
name: pull-request
description: Create, update, resolve conflicts on, and manage GitHub Pull Requests without AI attribution and without ever merging or pushing to protected base branches.
---

# Pull Request & Release Workflow

Use this skill whenever the user asks to create a PR, update a PR description, resolve PR merge conflicts, or handle post-merge release tagging.

## Core Safety Rules (Non-Negotiable)

- **No AI attribution:** Never add `Generated with Claude Code`, `Co-Authored-By: Claude`, or any AI attribution line to PR titles, PR bodies, or commit messages. When editing an existing PR body that contains any AI attribution line, remove it.
- **Never merge pull requests:** The user reviews and merges every PR manually through the GitHub web UI. Never perform any action that merges a PR or lands changes into a base branch:
  - Never run `gh pr merge` (with or without `--auto`).
  - Never call GitHub merge APIs or equivalent CLI commands.
  - Never push a locally resolved merge or fast-forward merge directly to a PR's base branch.
- **Never push to protected branches:** Never push directly to `main`, `master`, `develop`, or any `release/*` branch unless explicitly instructed for a dedicated release workflow step approved by the user.
- **Use the correct Git identity:** Do not modify global Git identity settings unnecessarily.

## Workflow 1: Creating or Updating a Pull Request

1. **Inspect Context & Conventions:**
   - Check `CLAUDE.md`, `AGENTS.md`, and `.claude/CLAUDE.md` (if present).
   - Look for a PR template in the project you're working on: `pull_request_template.md` (any letter case) in `.github/`, the repository root or `docs/`, or a `PULL_REQUEST_TEMPLATE/` folder in one of those places. If the folder holds several templates, ask the user which one to use.
   - If the project has no template, use this skill's [default template](assets/pull_request_template.md). Read it from the skill folder and don't copy it into the project. To see its HTML comments, open the file's source, not the Markdown preview.
   - Verify the current branch (`git branch --show-current`), unpushed commits (`git status`), and commit history against the target base branch (`git log <base>..HEAD --oneline` and `git diff <base>...HEAD --stat`).
2. **Verify Branch Safety:**
   - Ensure the head branch is a working branch and **not** `main`, `master`, `develop`, or `release/*`.
   - If unpushed local commits exist on the working branch, ask the user for approval before pushing the working branch to `origin`.
3. **Draft & Approve PR Details:**
   - Show the user the target base branch, head branch, PR title, and full PR body (following the project's template or the default one, without HTML comments, unused sections or AI attribution) and ask for approval before running `gh pr create` or `gh pr edit`:
     ```
     # Pull Request Proposal
     - Base: `<base-branch>` <- Head: `<head-branch>`
     - Title: <PR title>

     # Body
     <PR body>

     Create/update this PR? yes/no
     ```
4. **Execute & Stop:**
   - Once approved, run `gh pr create` (or `gh pr edit`) and return the PR URL to the user. Do not merge.

## Workflow 2: Resolving Merge Conflicts

1. **Inspect Conflict Scope:**
   - Fetch the latest remote refs (`git fetch origin`).
   - Check whether resolving conflicts by merging or rebasing `<base-branch>` into `<head-branch>` introduces unrelated commits or work into a sensitive branch (such as a `release/*` branch).
2. **Check Viability:**
   - **If resolving on the head branch is NOT viable** (e.g., it would pull unrelated changes into a release branch):
     - Stop immediately.
     - Explain the exact conflict and why resolving on the head branch is unsafe.
     - Present clear options (e.g., cherry-picking specific commits onto a fresh branch from base) and wait for the user's decision.
     - Never push to the base branch as a workaround.
   - **If resolving on the head branch IS viable:**
     - Resolve the conflicts cleanly on the PR's `<head-branch>` only.
     - Show the user the conflict resolution summary and ask for approval before committing and pushing to `<head-branch>`.
     - Push only to `<head-branch>`, provide the PR link, and **stop**—leaving final review and merge to the user.

## Workflow 3: Release Workflow & Tagging

1. **Inspect Project Conventions:**
   - Never assume a release process. Inspect existing workflows (`.github/workflows/*`), `package.json` / version files, and existing tags (`git tag --sort=-creatordate | head -n 10`).
   - Ensure consistent release branch naming (`release/<version>`) and update the appropriate version files on the release branch via normal PR review.
2. **Tagging Rules (Opt-In Only):**
   - Only create or push tags if the user explicitly mentions tagging.
   - Check if CI automatically creates tags or GitHub Releases on merge so you never create a duplicate release.
   - Before applying a tag, show the existing recent tags and ask the user to confirm the exact tag name and target commit:
     ```
     Recent tags: v1.2.0, v1.1.9, v1.1.8
     Proposed tag: `<tag-name>` on `<branch-or-commit>`

     Apply and push this tag? yes/no
     ```
   - After user approval, push only the tag (`git push origin <tag-name>`).