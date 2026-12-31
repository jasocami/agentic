import pytest
from pwdlib import exceptions

from core.security import hash_password, verify_password


PASSWORD = "correct horse battery staple"


def test_hash_is_not_the_plain_password_and_uses_argon2() -> None:
    password_hash = hash_password(PASSWORD)
    assert password_hash != PASSWORD
    assert password_hash.startswith("$argon2")


def test_same_password_gives_different_hashes() -> None:
    assert hash_password(PASSWORD) != hash_password(PASSWORD)


def test_verify_password() -> None:
    password_hash = hash_password(PASSWORD)
    assert verify_password(PASSWORD, password_hash) is True
    assert verify_password("wrong password", password_hash) is False


def test_verify_unknown_hash_raises() -> None:
    with pytest.raises(exceptions.UnknownHashError):
        verify_password(PASSWORD, "not-a-hash")
