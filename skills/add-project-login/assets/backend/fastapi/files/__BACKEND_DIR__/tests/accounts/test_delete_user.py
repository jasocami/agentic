from sqlalchemy.orm import Session
from fastapi import status

from apps.accounts.models import User
from config.main import app
from core.security import create_access_token


def auth(user: User) -> dict[str, str]:
    return {"Authorization": f"Bearer {create_access_token(user.id)}"}


def delete_user(client, actor: User, user: User):
    return client.delete(app.url_path_for("accounts-delete", user_id=user.id), headers=auth(actor))


def delete_me(client, user: User, password: str):
    # TestClient.delete() takes no body, so the generic request method is used.
    return client.request(
        "DELETE",
        app.url_path_for("accounts-delete-me"),
        json={"current_password": password},
        headers=auth(user),
    )


def test_staff_deletes_a_deactivated_user(db: Session, client, staff_user, make_user) -> None:
    user = make_user(is_active=False)

    assert delete_user(client, staff_user, user).status_code == status.HTTP_204_NO_CONTENT
    db.refresh(user)
    assert user.deleted_at is not None
    assert delete_user(client, staff_user, user).status_code == status.HTTP_404_NOT_FOUND


def test_staff_cannot_delete_themself(db: Session, client, staff_user) -> None:
    assert delete_user(client, staff_user, staff_user).status_code == status.HTTP_403_FORBIDDEN
    assert delete_me(client, staff_user, "correct horse battery staple").status_code == status.HTTP_403_FORBIDDEN
    db.refresh(staff_user)
    assert staff_user.deleted_at is None


def test_normal_user_cannot_delete_another_user(client, make_user) -> None:
    actor, other = make_user(), make_user()

    assert delete_user(client, actor, other).status_code == status.HTTP_403_FORBIDDEN


def test_normal_user_deletes_their_own_account(db: Session, client, make_user, login) -> None:
    user = make_user()
    tokens = login(user)

    response = delete_me(client, user, "correct horse battery staple")

    assert response.status_code == status.HTTP_204_NO_CONTENT, response.text
    db.refresh(user)
    assert user.deleted_at is not None
    assert user.password_hash is None
    assert user.email.endswith(f"@{User.ANONYMIZE_EMAIL_DOMAIN}")
    refresh = client.post(
        app.url_path_for("auth-refresh"),
        json={"refresh_token": tokens["refresh_token"]},
        headers={"Authorization": f"Bearer {tokens['access_token']}"},
    )
    assert refresh.status_code == status.HTTP_401_UNAUTHORIZED


def test_self_delete_needs_the_current_password(db: Session, client, make_user) -> None:
    user = make_user()

    response = delete_me(client, user, "wrong password")

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.json()["code"] == "incorrect_password"
    db.refresh(user)
    assert user.deleted_at is None
