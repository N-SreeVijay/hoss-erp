from datetime import datetime

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    actor: Mapped[str] = mapped_column(String(120), nullable=False)
    action: Mapped[str] = mapped_column(String(255), nullable=False)
    module: Mapped[str] = mapped_column(String(60), nullable=False)
    risk: Mapped[str] = mapped_column(String(20), nullable=False, default="Low")
    ip_address: Mapped[str] = mapped_column(String(60), nullable=False, default="127.0.0.1")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
