# Docker

Everything runs from `infra/docker-compose.yaml`, so the project stays isolated from your machine. The compose project is named `__SLUG__`.

| Service | Image | Port | What it does |
| -- | -- | -- | -- |
<!-- [services] -->

Source folders are bind-mounted into their containers, so code edits are visible at once. Shell scripts use LF line endings, enforced by `.gitattributes`.
