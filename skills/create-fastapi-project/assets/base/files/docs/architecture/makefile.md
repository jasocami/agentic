# Make commands

Run these from the repo root. Add `verbose=1` to pass `--verbose` to Docker Compose. The Makefile includes `infra/aliases.mk` when it exists, for your own targets.

| Command | What it does |
| -- | -- |
| `make build` | Builds the images. |
| `make up` | Starts the project. |
| `make down`, `make stop` | Removes or stops the containers. |
| `make down/remove-volumes` | Also deletes the volumes, including the database. |
| `make build/no-cache`, `down/clean-all`, `down/clean-remove-volumes` | Rebuilds without the cache, or removes containers with their images or volumes. |
<!-- [commands] -->
