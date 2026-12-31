# Frontend tests

The tests use Vitest, Vue Test Utils and jsdom. Run them with `make web/test`.

Tests sit next to the code, in `__tests__/` folders, and end in `.spec.ts`. `vitest.setup.ts` fills what jsdom lacks for Vuetify.

- Mount a component with the app's Vuetify instance: `global: { plugins: [vuetify] }`.
- Dialogs open in the page body. Mount with `attachTo: document.body`, search the body, and call `enableAutoUnmount(afterEach)`.
- Test the API client by replacing `fetch` with `vi.stubGlobal`.
