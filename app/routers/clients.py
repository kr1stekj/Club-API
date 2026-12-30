from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.database.database import get_db
from app.database.models import Client, Membership
from app.schemas.client import ClientCreate, ClientOut, ClientWithMembership
from app.services.membership_service import is_membership_active

router = APIRouter(tags=["clients"])


@router.post("/clients", response_model=ClientOut, status_code=status.HTTP_201_CREATED)
def create_client(payload: ClientCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Client).where(Client.phone == payload.phone)):
        raise HTTPException(status_code=409, detail="Клиент с таким телефоном уже существует")

    client = Client(name=payload.name, phone=payload.phone)
    db.add(client)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Клиент с таким телефоном уже существует")
    db.refresh(client)
    return client


@router.get("/clients/{client_id}", response_model=ClientWithMembership)
def get_client(client_id: int, db: Session = Depends(get_db)):
    client = db.scalar(
        select(Client)
        .options(selectinload(Client.memberships).selectinload(Membership.plan))
        .where(Client.id == client_id)
    )
    if client is None:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    active = next(
        (membership for membership in reversed(client.memberships)
         if is_membership_active(membership)),
        None,
    )
    return ClientWithMembership(
        id=client.id,
        name=client.name,
        phone=client.phone,
        active_membership=active,
    )


@router.get("/clients/phone/{client_phone}", response_model=ClientWithMembership)
def get_client_by_phone(
    client_phone: str,
    db: Session = Depends(get_db)
):
    client = db.scalar(
        select(Client)
        .options(
            selectinload(Client.memberships)
            .selectinload(Membership.plan)
        )
        .where(Client.phone == client_phone)
    )

    if client is None:
        raise HTTPException(
            status_code=404,
            detail="Клиент не найден"
        )

    active = next(
        (
            membership
            for membership in reversed(client.memberships)
            if is_membership_active(membership)
        ),
        None,
    )

    return ClientWithMembership(
        id=client.id,
        name=client.name,
        phone=client.phone,
        active_membership=active,
    )