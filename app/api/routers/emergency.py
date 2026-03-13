from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.emergency_case import EmergencyCase

router = APIRouter(prefix="/emergency", tags=["emergency"])


@router.get("/cases")
def list_emergency_cases(db: Session = Depends(get_db)) -> list[dict]:
    rows = db.scalars(select(EmergencyCase).order_by(EmergencyCase.id.desc())).all()
    return [
        {
            "id": e.id,
            "patient_name": e.patient_name,
            "condition": e.condition,
            "priority": e.priority,
            "status": e.status,
        }
        for e in rows
    ]
