# What accounts is

The same behavior on every stack.

## API

All paths are under `/api`. Errors are `{"code": "...", "message": "..."}`.

| Method and path | Who | Does |
| -- | -- | -- |
| `POST /auth/register` | anyone | Creates an active, non-staff user from `email`, `password`, `repeat_password`, names. Returns the user, no tokens. |
| `POST /auth/login` | anyone | Returns `access_token`, `refresh_token` and `user`. |
| `POST /auth/refresh` | access token, may be expired, plus `refresh_token` | Returns a new pair. |
| `POST /auth/logout` | same as refresh | Ends that session. 204. |
| `PUT /auth/change-password` | signed in | Ends every session and returns a new pair. |
| `GET`, `PATCH`, `DELETE /accounts/me` | signed in | Own account. `PATCH` takes names only. `DELETE` needs `current_password` and is refused to staff. |
| `POST`, `GET /accounts`, `GET`, `PATCH`, `DELETE /accounts/{id}` | staff | Manage other users. |

## Rules

- Passwords: 6 to 128 characters, hashed with Argon2id. Login takes the same time whether or not the email exists.
- Access tokens last 5 minutes and are not stored. Refresh tokens last 14 days, work once, and are stored only as a SHA-256 hash, one row for each login.
- A refresh token that comes back a second time ends every session of the user.
- Inactive and deleted users are rejected on every request.
- Staff can't change their own active or staff status, or delete their own account.
- Delete is soft and anonymizes the name, email and password. User rows are never removed.
- A staff user is created at startup when `ADMIN_EMAIL` and `ADMIN_PASSWORD` are set.
- Data that belongs to a user has an `owner_id`, every query filters on it, and another user's row is a 404.

## Frontend

- Pages: login, register, profile (details, names, password) and, for staff, users (list, search, add, edit, delete).
- Signed-out users go to login, signed-in users skip login and register, and staff pages and menu entries are for staff.
- A 401 renews the tokens once and repeats the request. One renewal runs at a time, also across tabs.
- Only a rejected token ends the session. A network or server error keeps it.
