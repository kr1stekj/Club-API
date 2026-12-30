from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.models import Plan


DEFAULT_PLANS = [
    {"id": 1, "name": "Разовое", "sessions_count": 1, "duration_days": 7, "price": Decimal("1000.00")},
    {"id": 2, "name": "8 занятий", "sessions_count": 8, "duration_days": 30, "price": Decimal("6000.00")},
    {"id": 3, "name": "Безлимит", "sessions_count": None, "duration_days": 30, "price": Decimal("9000.00")},
]


def seed_plans(db: Session) -> None:
    """Создаёт стартовые тарифы, не дублируя их при повторном запуске."""
    for plan_data in DEFAULT_PLANS:
        existing = db.scalar(select(Plan).where(Plan.id == plan_data["id"]))
        if existing is None:
            db.add(Plan(**plan_data))
    db.commit()
