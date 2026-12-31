from pydantic import BaseModel, ConfigDict, field_validator

from core.api_schema_fields import Name


class ItemCreate(BaseModel):
    name: Name


class ItemUpdate(BaseModel):
    name: Name | None = None

    @field_validator("name")
    @classmethod
    def reject_null(cls, value: object) -> object:
        if value is None:
            raise ValueError("Cannot be null.")
        return value


class ItemRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
