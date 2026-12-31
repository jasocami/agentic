# __TITLE__ security

How users log in, how sessions work, who can call which routes, and how each user's data stays private. The rules that apply to all code are in [rules.md](../rules.md).

## Passwords

- Users log in with an email and a password.
- Registration and user creation take `password` and `repeat_password`. The backend requires them to match and to have 6 to 128 characters, and returns 422 otherwise. A new password has the same length limits.
- Passwords are hashed with Argon2id through `pwdlib`. The random salt is stored inside the hash, in `User.password_hash`. The code lives in `core/security.py`.

## Tokens

- Sessions use JWT bearer tokens, signed and verified with PyJWT. Clients send the access token as `Authorization: Bearer <token>`.
- Every token has `sub` (the user id), `type` (`access` or `refresh`), `iat`, `exp` and `jti` (a random id). A refresh token also has `sid`, the id of its session row. An endpoint accepts only the type it expects.
- The signing algorithm is fixed in settings and passed explicitly when decoding. It is never read from the token.
- Access tokens last 5 minutes and are not stored on the server.
- Refresh tokens last 14 days. `accounts_refresh_token` holds one row for each login, with the SHA-256 hash of the session's current token, never the token itself. A refresh updates the row, so the table does not grow with use.
- Login deletes the user's expired rows. There is no background job, so rows of a user who never logs in again stay.
- Both lifetimes are settings, so they can change without touching code.

## Signing secret

`JWT_SECRET_KEY` is never stored in code or committed. It has no default: if it is missing or empty, the app, the migrations and `create_superuser` stop at startup with a validation error. To generate one:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

## Sessions

- Login (`POST /auth/login`) returns both tokens and the user. A wrong email or password returns 401 `invalid_credentials`. The right password of a deactivated account returns 403 `inactive_user`.
- Password change (`PUT /auth/change-password`) needs a valid access token and the current password, and rejects a new password equal to it. It revokes every refresh token of the user and returns a new pair, so only this client stays signed in. Access tokens already issued keep working until they expire. A wrong current password returns 400 `incorrect_password`, here and on `DELETE /accounts/me`.
- Refresh (`POST /auth/refresh`) takes the access token in the `Authorization` header and `refresh_token` in the body. Both must belong to the same active user. It returns a new pair.
- The access token sent to refresh or logout may be expired, because clients usually refresh after it expires. Its signature and type are still checked. No other endpoint accepts an expired token.
- A refresh token works once. The client stores the new one after each refresh and runs only one refresh at a time.
- If an older refresh token of a session comes back, the server revokes every session of that user, because the token was probably copied.
- Logout (`POST /auth/logout`) revokes that session only and returns 204. The access token keeps working until it expires. A refresh token that is invalid, already revoked or another user's also gets 204, and nothing is revoked.

## Permissions

`apps/accounts/dependencies.py` holds the checks, and other apps import them for their routes.

- `get_current_user` loads the user on every request and rejects one who is inactive or deleted, so deactivation takes effect on the next request.
- `get_user_for_refresh` does the same checks but accepts an expired access token. Only refresh and logout use it.
- `get_current_staff_user` also requires `is_staff`. Staff create, list, read, update, deactivate and delete other users.
- A staff user can't change their own `is_active` or `is_staff`, or delete their own account.
- Every user can change their own `first_name` and `last_name` with `PATCH /accounts/me`. Any other field returns 422.
- A user who is not staff can delete their own account with `DELETE /accounts/me`, sending the current password.
- `POST /auth/register` is public. It creates an active user who is not staff and ignores `is_staff` and `is_active`. It returns the user without tokens, so the client logs in next.
- `POST /accounts` is for staff only and also takes `is_staff` and `is_active`.

## Data isolation

A table with data that users create has an `owner_id` column that points to `accounts_user`, and every query filters on it. A row of another user is answered with 404, so its existence is not revealed.

## Users

- `is_staff` marks system administrators.
- `role` is a nullable text column with no list of values yet. Nothing uses it.
- `last_login` is set on each successful login.

## Deactivate and delete

Users are never removed from the database.

- **Deactivate** (`PATCH` with `is_active: false`) revokes all of the user's refresh tokens in the same transaction. Setting `is_active` back to `true` undoes it.
- **Delete** is final. It sets `is_active` to `false` and `deleted_at` to now, revokes all refresh tokens, and anonymizes the user with one new UUID: it replaces the first and last name, sets the email to `<uuid>@anonymize.invalid` and clears the password hash. The user's other data stays, linked to the anonymized user.
