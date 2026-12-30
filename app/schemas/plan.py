from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class PlanOut(BaseModel):
    id: int
    name: str
    sessions_count: int | None
    duration_days: int
    price: Decimal

    model_config = ConfigDict(from_attributes=True)
