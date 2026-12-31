# Frontend features

A feature is one folder in `src/features/` with the pages of one area and everything only they use. `features/items/` is the example to follow.

| Folder | Holds |
| -- | -- |
| `views/` | Pages, one per route. A view loads the data and puts components together. |
| `components/` | Parts that only this feature uses. |
| `api/` | The calls to the backend, and dummy data when an endpoint does not exist yet. |
| `stores/` | Pinia stores, only for state that more than one page needs. |
| `composables/` | Reusable logic with Vue reactivity. |
| `types/` | Interfaces that match the backend schemas. |
| `utils/` | Plain helpers. |

A feature only needs the folders it uses. A component changes its list only after the request succeeds, and keeps its dialog open with the API's message when it fails.

## Add a feature

1. Create `src/features/<feature>/`, named like the backend app.
2. Add the types, then the API calls, then the view.
3. Add a route in `src/router/index.ts` as a child of the layout route, and a menu entry in `layouts/components/NavigationDrawer.vue`.
4. Add tests in `__tests__/` folders.
