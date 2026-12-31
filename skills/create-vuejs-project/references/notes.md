# Template notes

## Markers

Shared files have comment markers. Other skills insert their lines above a marker with `kit.py`, so keep the markers. In a project without them, wire by hand.

| File | Markers |
| -- | -- |
| `src/main.ts` | `imports`, `setup` |
| `src/router/index.ts` | `imports`, `public-routes`, `layout-meta`, `routes`, `guards` |
| `src/layouts/components/AppBar.vue` | `app-bar-actions`, `imports`, `setup` |
| `src/layouts/components/NavigationDrawer.vue` | `imports`, `menu`, `admin-menu`, `filters` |

## Common problems

- **A new package is missing in the container:** the `node_modules` volume is old. Run `make build`, then `make web/install`.
- **An empty `node_modules` owned by root appears on the host:** it is the volume's mount point.
- **Ports 8080 is taken:** the dev server stops. Ask before stopping the other program.
- **Type check fails after a major release of `typescript` or `vue-tsc`:** check that the two support each other.
