# Frontend setup

`make up` serves the app at http://localhost:8080 and reloads when you edit a file. Its packages live in a Docker volume: after `package.json` changes, run `make build` and then `make web/install`.

Node and pnpm are not needed on your machine. Install them only if you want your editor to resolve the packages, and then run `pnpm install` from the frontend folder.

| Make command | What it does |
| -- | -- |
| `make web/fmt` | Formats and fixes what the linters can. |
| `make web/check` | Lints, type-checks and tests. Run it before you commit. |
| `make web/build` | Type-checks and builds to `dist/`. |

`VITE_API_BASE_URL` in `.env` is the address of the backend server. The app adds `/api` to it.
