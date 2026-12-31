# __TITLE__ documentation

The docs explain how the system works. Tasks, known bugs and technical debt are not here: track them outside the repo.

## Read before a change

| You are about to | Read |
| -- | -- |
| Change anything | [rules.md](rules.md) |
| Change Docker, env files or make targets | [architecture/docker.md](architecture/docker.md), [architecture/environment.md](architecture/environment.md), [architecture/makefile.md](architecture/makefile.md) |
| Commit, open a pull request or release | [architecture/git-and-releases.md](architecture/git-and-releases.md) |
<!-- [read-before] -->

## All pages

| Page | What it covers |
| -- | -- |
| [rules.md](rules.md) | The rules you must not break. |
| [architecture/structure.md](architecture/structure.md) | The repo and how its parts fit together. |
| [architecture/decisions.md](architecture/decisions.md) | The stack, conventions and deliberate exceptions. |
| [architecture/docker.md](architecture/docker.md) | Compose services, images, volumes and ports. |
| [architecture/environment.md](architecture/environment.md) | Env files and variables. |
| [architecture/makefile.md](architecture/makefile.md) | Make commands. |
| [architecture/git-and-releases.md](architecture/git-and-releases.md) | Git hooks, commits, pull requests and versioning. |
<!-- [pages] -->

## Writing docs

- State each fact in one page and link to it from the others.
- Describe only what the code does today. Designs for unbuilt features go in `planned.md`.
- Keep each paragraph and list item on one line.
- When you add, rename or remove a page, update this index.
