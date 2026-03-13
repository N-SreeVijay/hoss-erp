from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.prescription import Prescription

router = APIRouter(prefix="/pharmacy", tags=["pharmacy"])


@router.get("/prescriptions")
def list_prescriptions(db: Session = Depends(get_db)) -> list[dict]:
    rows = db.scalars(select(Prescription).order_by(Prescription.id.desc())).all()
    return [
        {
            "id": p.id,
            "rx_code": p.rx_code,
            "patient_name": p.patient_name,
            "drug_name": p.drug_name,
            "status": p.status,
        }
        for p in rows
    ]
