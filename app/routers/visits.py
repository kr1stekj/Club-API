from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Client, Visit
from app.schemas.visit import VisitCreated, VisitOut
from app.services.visit_service import register_visit

router = APIRouter(tags=["visits"])


@router.post(
    "/clients/{client_id}/visits",
    response_model=VisitCreated,
    status_code=status.HTTP_201_CREATED,
)
def create_visit(client_id: int, db: Session = Depends(get_db)):
    if db.get(Client, client_id) is None:
        raise HTTPException(status_code=404, detail="Клиент не найден")
    try:
        visit, remaining = register_visit(db, client_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return VisitCreated(
        id=visit.id,
        membership_id=visit.membership_id,
        visit_date=visit.visit_date,
        remaining_sessions=remaining,
    )


@router.get("/clients/{client_id}/visits", response_model=list[VisitOut])
def get_visits(client_id: int, db: Session = Depends(get_db)):
    if db.get(Client, client_id) is None:
        raise HTTPException(status_code=404, detail="Клиент не найден")
    return db.scalars(
        select(Visit)
        .where(Visit.client_id == client_id)
        .order_by(Visit.visit_date.desc(), Visit.id.desc())
    ).all()
