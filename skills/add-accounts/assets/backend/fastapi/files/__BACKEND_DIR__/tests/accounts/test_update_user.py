from sqlalchemy.orm import Session
from fastapi import status

from config.main import app


def test_partial_update_changes_only_sent_fields(db: Session, client, token_for, staff_user, make_user):
    token = token_for(staff_user)
    usr = make_user()
    first_name = "Foo"

    url = app.url_path_for("accounts-update", user_id=usr.id)
    body = {
        "first_name": first_name,
    }
    response = client.patch(
        url,
        json=body,
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == status.HTTP_200_OK

    rs = response.json()
    assert rs["first_name"] == first_name
    assert rs["email"] == usr.email
    assert rs["last_name"] == usr.last_name

    db.refresh(usr)
    assert usr.first_name == first_name
