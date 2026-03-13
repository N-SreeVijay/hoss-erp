from datetime import date, datetime

from pydantic import BaseModel


class PatientCreate(BaseModel):
    full_name: str
    date_of_birth: date | None = None
    gender: str = "Other"
    blood_group: str | None = None
    phone: str | None = None
    admission_type: str = "Outpatient"
    department: str = "General"
    assigned_doctor: str | None = None
    status: str = "Admitted"


class PatientOut(BaseModel):
    id: int
    patient_code: str
    full_name: str
    date_of_birth: date | None
    gender: str
    blood_group: str | None
    phone: str | None
    admission_type: str
    department: str
    assigned_doctor: str | None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class PatientPortalRequestCreate(BaseModel):
    title: str
    details: str


class PatientPortalRequestOut(BaseModel):
    id: int
    request_type: str
    title: str
    details: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class PatientPortalProfile(BaseModel):
    full_name: str
    email: str
    patient_code: str
    department: str
    assigned_doctor: str | None
    status: str
    communication_preference: str
    portal_note: str


class VisitSummaryOut(BaseModel):
    visit_date: str
    department: str
    clinician: str
    summary: str


class PatientPortalDashboardOut(BaseModel):
    profile: PatientPortalProfile
    requests: list[PatientPortalRequestOut]
    visit_summaries: list[VisitSummaryOut]
