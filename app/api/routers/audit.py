from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.audit_log import AuditLog

router = APIRouter(prefix="/audit", tags=["audit"])


@router.get("/logs")
def list_audit_logs(db: Session = Depends(get_db)) -> list[dict]:
    rows = db.scalars(select(AuditLog).order_by(AuditLog.id.desc())).all()
    return [
        {
            "id": a.id,
            "actor": a.actor,
            "action": a.action,
            "module": a.module,
            "risk": a.risk,
            "ip_address": a.ip_address,
            "created_at": a.created_at.isoformat(),
        }
        for a in rows
    ]
