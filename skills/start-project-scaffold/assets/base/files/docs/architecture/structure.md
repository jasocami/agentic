# Project structure

One repository, run with Docker Compose. The libraries are in [decisions.md](decisions.md).

## Top level

| Path | What it holds |
| -- | -- |
| `infra/` | `docker-compose.yaml` and infrastructure env files. |
| `docs/` | This documentation. |
| `.githooks/`, `.github/` | Commit message check and pull request template. |
| `Makefile` | Commands, see [makefile.md](makefile.md). |
| `VERSION`, `CHANGELOG.md` | See [git-and-releases.md](git-and-releases.md). |
<!-- [top-level] -->

Features are named alike in the backend and the frontend.
