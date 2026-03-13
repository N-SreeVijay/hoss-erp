from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.invoice import Invoice

router = APIRouter(prefix="/billing", tags=["billing"])


@router.get("/invoices")
def list_invoices(db: Session = Depends(get_db)) -> list[dict]:
    rows = db.scalars(select(Invoice).order_by(Invoice.id.desc())).all()
    return [
        {
            "id": i.id,
            "invoice_code": i.invoice_code,
            "patient_name": i.patient_name,
            "services": i.services,
            "amount": float(i.amount),
            "status": i.status,
        }
        for i in rows
    ]
