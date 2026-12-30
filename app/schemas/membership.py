from datetime import date

from pydantic import BaseModel, ConfigDict


class MembershipCreate(BaseModel):
    plan_id: int


class MembershipOut(BaseModel):
    id: int
    plan_id: int
    purchase_date: date
    expires_at: date
    remaining_sessions: int | None

    model_config = ConfigDict(from_attributes=True)
