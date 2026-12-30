from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Plan
from app.schemas.plan import PlanOut

router = APIRouter(tags=["plans"])


@router.get("/plans", response_model=list[PlanOut])
def get_plans(db: Session = Depends(get_db)):
    return db.scalars(select(Plan).order_by(Plan.id)).all()
