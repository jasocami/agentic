---
name: venv-uv
description: Manage Python execution, dependencies, and containers across Docker and host environments. Auto-invoke whenever running Python, uv, make, or Docker commands, managing dependencies, or setting up virtual environments outside Docker.
---

# Virtualization & Environment Workflow

Follow these rules whenever executing code, managing Python dependencies, or interacting with containers and the host system.

## 1. Core Execution & Host Isolation Rules

- **Default to Docker:** Run application code, tests, linters, scripts, and migrations **inside Docker** (`docker compose exec ...` or `docker exec ...`) by default.
- **Warn before host execution:** If a command must run on the host outside Docker (for example, `make` targets, local `uv` commands, or host scripts), **warn the user first** and explain why it is running on the host before executing.
- **Keep the host clean:** Nothing is installed globally on the host except `uv` and Docker (plus legacy `pyenv` on older projects).
  - **Never** run bare `pip install`, `python -m venv`, or create `requirements.txt` files.
  - **Never** install system packages (`apt`, `brew`, etc.) or alter host system configuration.
  - Host-level actions must remain read-only and reversible.
- **Work in the right place:** Use the appropriate tool and environment for the task (e.g., edit Jupyter notebooks with notebook editing tools rather than running ad hoc shell snippets that bypass the notebook). Preserve the project's intended workflow and source of truth.

## 2. Host `uv` Virtual Environments (`~/.uv-venvs/`)

When you need to run `uv` or Python tools on the host outside Docker:

- **Centralized environments only:** All `uv` virtual environments live in `~/.uv-venvs/` (`$UV_VENVS_ROOT`). **Never** create a local `.venv` folder inside a project directory (if you see an old local `.venv`, ignore it—do not recreate or use it).
- **Use the shell helpers:** Use the functions below, defined in `~/.bash_aliases` or `~/.bashrc`. Check that they exist first (`type uv-venv uv-activate uv-deactivate`, after sourcing those files). If any is missing, stop and point the developer to the gist in the note below. **Do not edit or redefine these functions.**
  - **Create:** `uv-venv <name> [uv venv options]` (e.g., `uv-venv myapp --python 3.12`) — creates `~/.uv-venvs/<name>`.
  - **Activate:** `uv-activate <name>` — activates the environment and exports `UV_PROJECT_ENVIRONMENT="$VIRTUAL_ENV"` so `uv add`, `uv sync`, and `uv run` target `~/.uv-venvs/<name>` without creating a local `.venv`.
  - **Deactivate:** `uv-deactivate` — deactivates the environment and unsets `UV_PROJECT_ENVIRONMENT`. *(Never use plain `deactivate`, which leaves `UV_PROJECT_ENVIRONMENT` set.)*

> **Note for human developers:** If you are setting up a new machine and do not yet have `uv-venv`, `uv-activate`, and `uv-deactivate` installed in your `~/.bash_aliases` or `~/.bashrc`, you can copy them from:
> https://gist.github.com/jasocami/9e39bfe34ad2c3f93baaa920a69cec60#file-uv-centralized-venv-md

### Executing Host `uv` Commands Safely in Subshells

Because non-interactive shells do not always load `~/.bash_aliases` automatically:
1. Source `~/.bash_aliases` (or `~/.bashrc`) first so `uv-activate` and `uv-deactivate` are available:
   ```bash
   source ~/.bash_aliases 2>/dev/null || source ~/.bashrc 2>/dev/null
   ```
2. Check available environments in `~/.uv-venvs/` (`ls ~/.uv-venvs`) or ask the user which environment name to use if it is not obvious from the project name.
3. Run your commands inside an activated session and always deactivate afterward:
   ```bash
   uv-activate <env-name>
   uv run <command>
   uv-deactivate
   ```
4. Never run `uv add` or `uv sync` on the host without activating the target `~/.uv-venvs/<name>` environment first, otherwise `uv` will create an unwanted local `.venv`.

## 3. Legacy `pyenv` Projects

- Not all repositories have been migrated to `uv` yet. Some older projects still use `pyenv` (indicated by a `.python-version` file and the absence of `uv.lock`).
- When working in a legacy `pyenv` project:
  - Do **not** force-migrate it to `uv` unless the user explicitly asks to upgrade the project.
  - Respect its existing `pyenv` environment on the host (after warning the user if running outside Docker) or run inside its Docker container if available.