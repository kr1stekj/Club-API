from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Client, Membership, Plan
from app.schemas.membership import MembershipCreate, MembershipOut
from app.services.membership_service import create_membership, get_active_membership

router = APIRouter(tags=["memberships"])


@router.post(
    "/clients/{client_id}/memberships",
    response_model=MembershipOut,
    status_code=status.HTTP_201_CREATED,
)
def buy_membership(
    client_id: int,
    payload: MembershipCreate,
    db: Session = Depends(get_db),
):
    client = db.get(Client, client_id)
    if client is None:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    plan = db.scalar(select(Plan).where(Plan.id == payload.plan_id))
    if plan is None:
        raise HTTPException(status_code=404, detail="Тариф не найден")

    if get_active_membership(db, client_id) is not None:
        raise HTTPException(status_code=409, detail="У клиента уже есть активный абонемент")

    return create_membership(db, client_id, plan)
