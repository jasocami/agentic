from pydantic import BaseModel, ConfigDict, field_validator

from core.api_schema_fields import Name


class __MODEL__Create(BaseModel):
    name: Name


class __MODEL__Update(BaseModel):
    name: Name | None = None

    @field_validator("name")
    @classmethod
    def reject_null(cls, value: object) -> object:
        if value is None:
            raise ValueError("Cannot be null.")
        return value


class __MODEL__Read(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
