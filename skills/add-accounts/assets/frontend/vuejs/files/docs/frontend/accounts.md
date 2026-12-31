# Accounts in the frontend

Login, registration, the profile page and user management live in `src/features/accounts/`. The server side is in [security](../security/security.md).

## Token renewal

Access tokens are short-lived. `src/core/api/session.ts` handles the renewal. When a request gets a 401, the client asks for a new token pair once and repeats the request. Requests that fail at the same time share one renewal call, because a refresh token can be used only once. If the server rejects the renewal with a 401, the session ends and the user goes back to the login page. After any other failure, such as a network error or a 500, the request fails and the tokens are kept.

Tabs of one browser share the stored tokens, so the auth store runs refresh and logout under a [Web Lock](https://developer.mozilla.org/en-US/docs/Web/API/Web_Locks_API), one tab at a time. Before it uses its refresh token, it reads `localStorage` again. It takes over newer tokens of the same user. If the tokens are gone or belong to another user, the session ends in this tab. Web Locks needs HTTPS or `localhost`. On any other address two tabs that renew at the same moment can still send the same token.

`main.ts` connects the auth store to `session.ts`, so `core/` never imports from a feature.

## Token storage

Both tokens are in `localStorage`, under `__SLUG___access_token` and `__SLUG___refresh_token`, where any script on the page can read them. Refresh token rotation limits the risk. An `httpOnly` cookie would remove it and needs a change in the API.

## Pages and access

The routes are in `src/router/index.ts`, and the types of their `meta` flags are in `router/types/router.types.ts`.

| Flag | Effect |
| -- | -- |
| `requiresAuth: true` | Sends signed-out users to the login page. |
| `guestOnly: true` | Sends signed-in users to the dashboard. |
| `requiresStaff: true` | Sends users who are not staff to the dashboard. |

Child routes inherit `meta`, so pages under the layout and under `/admin` need no flags of their own. A page under `/admin` that every signed-in user may open sets `meta: { requiresStaff: false }`. This only controls what the user sees: the backend checks the permissions.

A menu entry with `staffOnly: true` is shown to staff only. Set it on each entry, not on the group: a group is shown when the user can see at least one of its entries.
