# Frontend structure

The source is split by feature, with shared code and app plumbing around it.

## Tree

```text
src/
├── core/                # app plumbing: HTTP client, env and Vuetify setup
├── features/<feature>/  # one folder per feature
├── layouts/             # app bar, navigation drawer and menu
├── shared/              # code used by more than one feature
├── assets/scss/         # main.scss, the app's own global styles
├── router/              # routes and the route meta types
├── App.vue
└── main.ts
```

## Naming

| File | Name |
| -- | -- |
| Page | `<Name>View.vue`, in `views/` |
| Component | `PascalCase.vue`, in `components/` |
| API calls | `<name>.api.ts`, in `api/` |
| Store | `<name>.store.ts`, in `stores/` |
| Types | `<name>.types.ts`, in `types/` |
| Composable | `use<Name>.ts`, in `composables/` |
| Test | `<Name>.spec.ts`, in `__tests__/` |

Imports use the `@` alias for `src/`.

## Code conventions

- In a `.vue` file the `<template>` comes first and `<script setup lang="ts">` after it.
- Component defaults are set in `core/plugins/vuetify.ts`. Change a look there before you repeat props in views.
- Prefer Vuetify's utility classes. Styles for one component go in its `<style scoped>` block.
- Every table binds a `loading` variable to the `loading` prop of `v-data-table`.
- Prettier owns the layout of the code.
