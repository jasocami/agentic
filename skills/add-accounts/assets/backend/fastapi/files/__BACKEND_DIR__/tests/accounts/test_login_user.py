from fastapi import status

from config.main import app

PASSWORD = "correct horse battery staple"


def log_in(client, email: str, password: str):
    return client.post(app.url_path_for("auth-login"), json={"email": email, "password": password})


def test_deactivated_user_with_the_right_password_is_forbidden(client, make_user) -> None:
    user = make_user(is_active=False)

    response = log_in(client, user.email, PASSWORD)

    assert response.status_code == status.HTTP_403_FORBIDDEN
    assert response.json()["code"] == "inactive_user"


def test_deactivated_user_with_a_wrong_password_is_not_revealed(client, make_user) -> None:
    user = make_user(is_active=False)

    response = log_in(client, user.email, "wrong password")

    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json()["code"] == "invalid_credentials"
