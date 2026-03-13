from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.appointment import Appointment
from app.models.emergency_case import EmergencyCase
from app.models.patient import Patient

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary")
def dashboard_summary(db: Session = Depends(get_db)) -> dict:
    patient_count = db.scalar(select(func.count(Patient.id))) or 0
    appointment_count = db.scalar(select(func.count(Appointment.id))) or 0
    emergency_count = db.scalar(select(func.count(EmergencyCase.id)).where(EmergencyCase.status == "Active")) or 0

    return {
        "total_patients": patient_count,
        "appointments_today": appointment_count,
        "active_emergency_cases": emergency_count,
        "bed_occupancy": 78,
    }
