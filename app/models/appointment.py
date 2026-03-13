from datetime import datetime

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Appointment(Base):
    __tablename__ = "appointments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    patient_name: Mapped[str] = mapped_column(String(120), nullable=False)
    doctor_name: Mapped[str] = mapped_column(String(120), nullable=False)
    department: Mapped[str] = mapped_column(String(80), nullable=False)
    appointment_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    appointment_type: Mapped[str] = mapped_column(String(50), nullable=False, default="Consult")
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="Scheduled")
