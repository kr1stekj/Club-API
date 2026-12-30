from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.models import Membership, Visit
from app.services.membership_service import is_membership_active


def register_visit(db: Session, client_id: int) -> tuple[Visit, int | None]:
    """Регистрирует посещение и списывает занятие в одной транзакции."""
    membership = db.scalar(
        select(Membership)
        .where(Membership.client_id == client_id)
        .order_by(Membership.id.desc())
    )

    # Если последний абонемент истёк/исчерпан, проверяем и более ранние:
    # это важно, если в истории есть несколько покупок.
    if membership is None or not is_membership_active(membership):
        membership = db.scalar(
            select(Membership)
            .where(Membership.client_id == client_id)
            .order_by(Membership.id.desc())
        )
        if membership is None or not is_membership_active(membership):
            raise ValueError("Нет активного абонемента")

    try:
        if membership.remaining_sessions is not None:
            membership.remaining_sessions -= 1

        visit = Visit(
            client_id=client_id,
            membership_id=membership.id,
            visit_date=datetime.now(),
        )
        db.add(visit)
        db.commit()
        db.refresh(visit)
        return visit, membership.remaining_sessions
    except Exception:
        db.rollback()
        raise
