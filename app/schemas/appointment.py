from datetime import datetime

from pydantic import BaseModel


class AppointmentCreate(BaseModel):
    patient_name: str
    doctor_name: str
    department: str
    appointment_time: datetime
    appointment_type: str = "Consult"
    status: str = "Scheduled"


class AppointmentOut(BaseModel):
    id: int
    patient_name: str
    doctor_name: str
    department: str
    appointment_time: datetime
    appointment_type: str
    status: str

    class Config:
        from_attributes = True
