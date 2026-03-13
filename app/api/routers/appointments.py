from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.appointment import Appointment
from app.schemas.appointment import AppointmentCreate, AppointmentOut

router = APIRouter(prefix="/appointments", tags=["appointments"])


@router.get("", response_model=list[AppointmentOut])
def list_appointments(db: Session = Depends(get_db)) -> list[Appointment]:
    return db.scalars(select(Appointment).order_by(Appointment.appointment_time.asc())).all()


@router.post("", response_model=AppointmentOut, status_code=status.HTTP_201_CREATED)
def create_appointment(payload: AppointmentCreate, db: Session = Depends(get_db)) -> Appointment:
    row = Appointment(
        patient_name=payload.patient_name,
        doctor_name=payload.doctor_name,
        department=payload.department,
        appointment_time=payload.appointment_time,
        appointment_type=payload.appointment_type,
        status=payload.status,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row
