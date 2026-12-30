from datetime import date, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.models import Membership, Plan


def is_membership_active(membership: Membership, today: date | None = None) -> bool:
    today = today or date.today()
    return (
        membership.expires_at >= today
        and (membership.remaining_sessions is None or membership.remaining_sessions > 0)
    )


def get_active_membership(db: Session, client_id: int) -> Membership | None:
    memberships = db.scalars(
        select(Membership)
        .where(Membership.client_id == client_id)
        .order_by(Membership.id.desc())
    ).all()
    return next((m for m in memberships if is_membership_active(m)), None)


def create_membership(db: Session, client_id: int, plan: Plan) -> Membership:
    today = date.today()
    membership = Membership(
        client_id=client_id,
        plan_id=plan.id,
        purchase_date=today,
        expires_at=today + timedelta(days=plan.duration_days),
        remaining_sessions=plan.sessions_count,
    )
    db.add(membership)
    db.commit()
    db.refresh(membership)
    return membership
