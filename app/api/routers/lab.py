from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.lab_order import LabOrder

router = APIRouter(prefix="/lab", tags=["lab"])


@router.get("/orders")
def list_lab_orders(db: Session = Depends(get_db)) -> list[dict]:
    rows = db.scalars(select(LabOrder).order_by(LabOrder.id.desc())).all()
    return [
        {
            "id": o.id,
            "order_code": o.order_code,
            "patient_name": o.patient_name,
            "test_name": o.test_name,
            "ordered_by": o.ordered_by,
            "status": o.status,
            "result_flag": o.result_flag,
        }
        for o in rows
    ]
