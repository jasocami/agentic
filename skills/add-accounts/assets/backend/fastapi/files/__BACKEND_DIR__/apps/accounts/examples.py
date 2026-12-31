from core.api_examples import Examples


_REGULAR_USER = {
    "id": 1,
    "first_name": "Ada",
    "last_name": "Lovelace",
    "email": "ada@example.com",
    "is_active": True,
    "is_staff": False,
    "role": None,
    "created_at": "2026-12-15T10:30:00",
    "last_login": "2026-12-20T18:05:00",
}
_STAFF_USER = {
    "id": 2,
    "first_name": "Grace",
    "last_name": "Hopper",
    "email": "grace@example.com",
    "is_active": True,
    "is_staff": True,
    "role": "admin",
    "created_at": "2026-12-01T08:00:00",
    "last_login": None,
}
_TOKENS = {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.access.signature",
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.refresh.signature",
    "token_type": "bearer",
}

# AUTHENTICATION ------------------------

USER_REGISTER: Examples = {
    "user": {
        "summary": "A new user",
        "value": {
            "first_name": "Ada",
            "last_name": "Lovelace",
            "email": "ada@example.com",
            "password": "correct-horse-battery",
            "repeat_password": "correct-horse-battery",
        },
    },
}

USER_LOGIN: Examples = {
    "credentials": {
        "summary": "Email and password",
        "value": {"email": "ada@example.com", "password": "correct-horse-battery"},
    },
}

REFRESH_TOKEN_REQUEST: Examples = {
    "refresh_token": {"summary": "The refresh token", "value": {"refresh_token": _TOKENS["refresh_token"]}},
}

PASSWORD_CHANGE: Examples = {
    "password": {
        "summary": "Current and new password",
        "value": {"current_password": "correct-horse-battery", "new_password": "staple-battery-horse"},
    },
}

TOKEN_PAIR: Examples = {
    "tokens": {"summary": "A new token pair", "value": _TOKENS},
}

TOKEN: Examples = {
    "login": {"summary": "Tokens and the logged-in user", "value": {**_TOKENS, "user": _REGULAR_USER}},
}

# ACCOUNTS ------------------------

USER_CREATE: Examples = {
    "regular": {
        "summary": "A regular user",
        "value": {
            "first_name": "Ada",
            "last_name": "Lovelace",
            "email": "ada@example.com",
            "password": "correct-horse-battery",
            "repeat_password": "correct-horse-battery",
            "is_active": True,
            "is_staff": False,
        },
    },
    "staff": {
        "summary": "A staff user",
        "value": {
            "first_name": "Grace",
            "last_name": "Hopper",
            "email": "grace@example.com",
            "password": "correct-horse-battery",
            "repeat_password": "correct-horse-battery",
            "is_active": True,
            "is_staff": True,
        },
    },
}

USER_UPDATE: Examples = {
    "rename": {"summary": "Change the name", "value": {"first_name": "Augusta", "last_name": "King"}},
    "email": {"summary": "Change the email", "value": {"email": "augusta@example.com"}},
    "deactivate": {"summary": "Deactivate the user", "value": {"is_active": False}},
}

PROFILE_UPDATE: Examples = {
    "rename": {"summary": "Change the name", "value": {"first_name": "Augusta", "last_name": "King"}},
    "clear": {"summary": "Remove the last name", "value": {"last_name": None}},
}

USER_READ: Examples = {
    "regular": {"summary": "A regular user", "value": _REGULAR_USER},
    "staff": {"summary": "A staff user", "value": _STAFF_USER},
}

USER_LIST: Examples = {
    "users": {"summary": "All users", "value": [_REGULAR_USER, _STAFF_USER]},
}

ACCOUNT_DELETE: Examples = {
    "password": {"summary": "The current password", "value": {"current_password": "correct-horse-battery"}},
}
