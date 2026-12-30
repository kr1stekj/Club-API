import re

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.schemas.membership import MembershipOut


class ClientCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    phone: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Имя не должно быть пустым")
        return value

    @field_validator("phone")
    @classmethod
    def normalize_phone(cls, value: str) -> str:
        value = value.strip()
        digits = re.sub(r"\D", "", value)
        if not 7 <= len(digits) <= 15:
            raise ValueError("Телефон должен содержать от 7 до 15 цифр")
        return digits


class ClientOut(BaseModel):
    id: int
    name: str
    phone: str

    model_config = ConfigDict(from_attributes=True)


class ClientWithMembership(ClientOut):
    active_membership: MembershipOut | None = None
