# Shared code and layout

| File | What it is |
| -- | -- |
| `shared/components/BaseCard.vue` | The card every view uses, with `#title`, `#content` and `#actions` slots. |
| `shared/components/BaseDialog.vue` | The dialog every view uses, a `BaseCard` in a `v-dialog`. |
| `shared/components/RowActions.vue` | The edit and delete buttons of a table row. |
| `shared/components/ConfirmDeleteDialog.vue` | Asks before deleting. |
| `shared/components/BooleanIcon.vue` | A yes or no icon for table cells. |
| `shared/types/list.types.ts` | The types of a named list entry and its form values. |
| `shared/utils/nameRules.ts` | Form rules for names, with the same limits as the API. |

Content in a view goes in one or more `BaseCard`s. When a dialog holds a form, put the `v-form` in `#content`, give it an id from `useId`, and set `form` to that id on the submit button.

Every page renders inside `layouts/BaseLayout.vue`, which adds the app bar and the navigation drawer. Menu entries are in the `MENU` list of `layouts/components/NavigationDrawer.vue`.
