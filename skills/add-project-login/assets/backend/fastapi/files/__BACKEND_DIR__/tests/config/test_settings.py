import pytest
from pydantic import ValidationError

from config.settings import Settings


@pytest.mark.parametrize("secret", [None, ""], ids=["missing", "empty"])
def test_settings_need_a_signing_secret(monkeypatch: pytest.MonkeyPatch, secret: str | None) -> None:
    if secret is None:
        monkeypatch.delenv("JWT_SECRET_KEY", raising=False)
    else:
        monkeypatch.setenv("JWT_SECRET_KEY", secret)

    with pytest.raises(ValidationError, match="jwt_secret_key"):
        Settings(_env_file=None)
