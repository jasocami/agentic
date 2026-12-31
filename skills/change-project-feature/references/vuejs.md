# The chain in a Vue frontend

| Layer | Where | Check |
| -- | -- | -- |
| Types | `features/<name>/types/`, `shared/types/` | Match the backend schemas. A generic type such as `NamedItem` needs its own type once the feature has more fields. |
| API calls | `features/<name>/api/` | Paths, payloads, `core/api/resource.ts` users. |
| State | `features/<name>/stores/`, `composables/` | Copies of the data that must update too. |
| UI | `components/`, `views/` | Form fields and rules, table headers, search keys, empty values, dialogs that reset on open. For dates, `v-text-field type="date"` keeps the API's `YYYY-MM-DD` string; `v-date-input` works with `Date` objects, so convert without going through UTC. |
| Navigation | `router/index.ts`, menu `MENU` | Only for new or removed pages. |
| Tests | `__tests__/` | Mocked responses need the new field. |

The same limit checked in a form must match the API, and the API stays the one that enforces it. Run `make web/fmt` and `make web/check`.
