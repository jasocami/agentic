# API and routing

## Talking to the API

All requests go through `src/core/api/client.ts`, which exports `get<T>`, `post<T>`, `put<T>`, `patch<T>` and `del<T>`. Each feature wraps them in its own `api/` file. For a path with list, create, update and delete calls, use `resource<Item, Values>(path)` from `resource.ts`.

The client throws an `ApiError` for a failed response, with the `status`, `code` and `message` the backend sends. Show errors with `v-alert`, and get the text from `errorMessage(error)`.

`core/api/session.ts` is the hook for authentication: whatever is connected to it supplies the access token and renews it. Without login, nothing is connected.

## Routes and menu

Routes are in `src/router/index.ts`, as children of the layout route. The `name` of a route is what the menu and links use.
