from typing import Annotated, Self
from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    StringConstraints,
    field_validator,
    model_validator,
)

from core.api_schema_fields import FormattedDatetime


class UserRegister(BaseModel):
    first_name: str | None = Field(default=None, max_length=64)
    last_name: str | None = Field(default=None, max_length=64)
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)
    repeat_password: str = Field(min_length=6, max_length=128)

    @model_validator(mode="after")
    def passwords_match(self) -> Self:
        if self.password != self.repeat_password:
            raise ValueError("Passwords do not match.")
        return self


class UserCreate(UserRegister):
    is_active: bool = Field(default=True)
    is_staff: bool = Field(default=False)


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class PasswordChange(BaseModel):
    current_password: str = Field(min_length=1, max_length=128)
    new_password: str = Field(min_length=6, max_length=128)


class AccountDelete(BaseModel):
    current_password: str = Field(min_length=1, max_length=128)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str | None
    last_name: str | None
    email: EmailStr
    is_active: bool
    is_staff: bool
    role: str | None
    created_at: FormattedDatetime
    last_login: FormattedDatetime | None


class UserUpdate(BaseModel):
    first_name: str | None = Field(default=None, max_length=64)
    last_name: str | None = Field(default=None, max_length=64)
    email: EmailStr | None = None
    is_active: bool | None = None
    is_staff: bool | None = None

    @field_validator("email", "is_active", "is_staff")
    @classmethod
    def reject_null(cls, value: object) -> object:
        if value is None:
            raise ValueError("Cannot be null.")
        return value

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.strip().lower()


# What a user can change on their own account. Any other field is rejected.
class ProfileUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    first_name: Annotated[str, StringConstraints(strip_whitespace=True, max_length=64)] | None = None
    last_name: Annotated[str, StringConstraints(strip_whitespace=True, max_length=64)] | None = None

    @field_validator("first_name", "last_name")
    @classmethod
    def blank_to_null(cls, value: str | None) -> str | None:
        return value or None


class RefreshTokenRequest(BaseModel):
    refresh_token: str


class TokenPairResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenResponse(TokenPairResponse):
    user: UserRead
