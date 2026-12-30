from datetime import datetime

from pydantic import BaseModel, ConfigDict


class VisitOut(BaseModel):
    id: int
    membership_id: int
    visit_date: datetime

    model_config = ConfigDict(from_attributes=True)


class VisitCreated(VisitOut):
    remaining_sessions: int | None
