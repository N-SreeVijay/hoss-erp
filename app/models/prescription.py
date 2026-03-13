from datetime import datetime

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Prescription(Base):
    __tablename__ = "prescriptions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    rx_code: Mapped[str] = mapped_column(String(40), unique=True, nullable=False, index=True)
    patient_name: Mapped[str] = mapped_column(String(120), nullable=False)
    drug_name: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="Processing")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
