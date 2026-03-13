from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.security import get_current_role, get_current_user_claims
from app.db.session import get_db
from app.models.audit_log import AuditLog
from app.models.patient import Patient
from app.models.patient_portal_request import PatientPortalRequest
from app.schemas.patient import (
    PatientCreate,
    PatientOut,
    PatientPortalDashboardOut,
    PatientPortalProfile,
    PatientPortalRequestCreate,
    PatientPortalRequestOut,
    VisitSummaryOut,
)

router = APIRouter(prefix="/patients", tags=["patients"])

PATIENT_PORTAL_SUMMARIES: dict[str, list[VisitSummaryOut]] = {
    "patient@medicore.local": [
        VisitSummaryOut(
            visit_date="2026-03-10",
            department="Family Medicine",
            clinician="Dr. Rajan",
            summary="Reviewed fatigue and blood pressure trend. Continue hydration, walking program, and follow-up labs.",
        ),
        VisitSummaryOut(
            visit_date="2026-02-12",
            department="Wellness Clinic",
            clinician="Nurse Sunitha",
            summary="Preventive screening completed. Immunization status checked and patient education shared in portal.",
        ),
    ]
}


def _portal_patient_row(db: Session, claims: dict) -> Patient | None:
    full_name = str(claims.get("full_name", "")).strip()
    email = str(claims.get("email", "")).strip().lower()

    if full_name:
        row = db.scalar(select(Patient).where(Patient.full_name == full_name))
        if row:
            return row

    if email == "patient@medicore.local":
        return db.scalar(select(Patient).where(Patient.full_name == "Patient User"))

    return None


def _portal_profile(db: Session, claims: dict) -> PatientPortalProfile:
    email = str(claims.get("email", "")).strip().lower()
    full_name = str(claims.get("full_name", "")).strip() or "Patient User"
    patient = _portal_patient_row(db, claims)

    return PatientPortalProfile(
        full_name=patient.full_name if patient else full_name,
        email=email,
        patient_code=patient.patient_code if patient else "P-PORTAL",
        department=patient.department if patient else "Patient Portal",
        assigned_doctor=patient.assigned_doctor if patient else "Assigned at confirmation",
        status=patient.status if patient else "Active",
        communication_preference="WhatsApp and Email",
        portal_note="Use this workspace for demographics, consent, secure messages, forms, and self-scheduling.",
    )


def _portal_requests(db: Session, email: str) -> list[PatientPortalRequest]:
    return db.scalars(
        select(PatientPortalRequest)
        .where(PatientPortalRequest.email == email)
        .order_by(PatientPortalRequest.created_at.desc())
        .limit(12)
    ).all()


def _create_request(
    db: Session,
    claims: dict,
    request_type: str,
    payload: PatientPortalRequestCreate,
) -> PatientPortalRequest:
    email = str(claims.get("email", "")).strip().lower()
    profile = _portal_profile(db, claims)
    row = PatientPortalRequest(
        email=email,
        patient_name=profile.full_name,
        request_type=request_type,
        title=payload.title,
        details=payload.details,
        status="Submitted",
    )
    db.add(row)
    db.add(
        AuditLog(
            actor=email,
            action=f"Patient portal request: {request_type}",
            module="patients",
            risk="Low",
            ip_address="127.0.0.1",
        )
    )
    db.commit()
    db.refresh(row)
    return row


def _patient_only(role: str) -> None:
    if role not in {"patient", "super_admin"}:
        raise HTTPException(status_code=403, detail="This endpoint is available only in patient self-service mode")


@router.get("", response_model=list[PatientOut])
def list_patients(
    db: Session = Depends(get_db),
    claims: dict = Depends(get_current_user_claims),
    current_role: str = Depends(get_current_role),
) -> list[Patient]:
    if current_role == "patient":
        patient = _portal_patient_row(db, claims)
        return [patient] if patient else []
    return db.scalars(select(Patient).order_by(Patient.id.desc())).all()


@router.post("", response_model=PatientOut, status_code=status.HTTP_201_CREATED)
def create_patient(payload: PatientCreate, db: Session = Depends(get_db)) -> Patient:
    latest_id = db.scalar(select(func.max(Patient.id))) or 0
    patient_code = f"P-{(478 + latest_id + 1):05d}"

    row = Patient(
        patient_code=patient_code,
        full_name=payload.full_name,
        date_of_birth=payload.date_of_birth,
        gender=payload.gender,
        blood_group=payload.blood_group,
        phone=payload.phone,
        admission_type=payload.admission_type,
        department=payload.department,
        assigned_doctor=payload.assigned_doctor,
        status=payload.status,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


@router.get("/self/dashboard", response_model=PatientPortalDashboardOut)
def patient_self_dashboard(
    db: Session = Depends(get_db),
    claims: dict = Depends(get_current_user_claims),
    current_role: str = Depends(get_current_role),
) -> PatientPortalDashboardOut:
    _patient_only(current_role)
    email = str(claims.get("email", "")).strip().lower()
    return PatientPortalDashboardOut(
        profile=_portal_profile(db, claims),
        requests=[PatientPortalRequestOut.model_validate(row) for row in _portal_requests(db, email)],
        visit_summaries=PATIENT_PORTAL_SUMMARIES.get(email, []),
    )


@router.post("/self/demographics-update", response_model=PatientPortalRequestOut, status_code=status.HTTP_201_CREATED)
def submit_demographics_update(
    payload: PatientPortalRequestCreate,
    db: Session = Depends(get_db),
    claims: dict = Depends(get_current_user_claims),
    current_role: str = Depends(get_current_role),
) -> PatientPortalRequest:
    _patient_only(current_role)
    return _create_request(db, claims, "portal_demographics_update", payload)


@router.post("/self/communication-preferences", response_model=PatientPortalRequestOut, status_code=status.HTTP_201_CREATED)
def submit_communication_preferences(
    payload: PatientPortalRequestCreate,
    db: Session = Depends(get_db),
    claims: dict = Depends(get_current_user_claims),
    current_role: str = Depends(get_current_role),
) -> PatientPortalRequest:
    _patient_only(current_role)
    return _create_request(db, claims, "communication_preferences", payload)


@router.post("/self/consent-management", response_model=PatientPortalRequestOut, status_code=status.HTTP_201_CREATED)
def submit_consent_management(
    payload: PatientPortalRequestCreate,
    db: Session = Depends(get_db),
    claims: dict = Depends(get_current_user_claims),
    current_role: str = Depends(get_current_role),
) -> PatientPortalRequest:
    _patient_only(current_role)
    return _create_request(db, claims, "consent_management", payload)


@router.post("/self/self-scheduling", response_model=PatientPortalRequestOut, status_code=status.HTTP_201_CREATED)
def submit_self_scheduling(
    payload: PatientPortalRequestCreate,
    db: Session = Depends(get_db),
    claims: dict = Depends(get_current_user_claims),
    current_role: str = Depends(get_current_role),
) -> PatientPortalRequest:
    _patient_only(current_role)
    return _create_request(db, claims, "self_scheduling", payload)


@router.post("/self/secure-messaging", response_model=PatientPortalRequestOut, status_code=status.HTTP_201_CREATED)
def submit_secure_message(
    payload: PatientPortalRequestCreate,
    db: Session = Depends(get_db),
    claims: dict = Depends(get_current_user_claims),
    current_role: str = Depends(get_current_role),
) -> PatientPortalRequest:
    _patient_only(current_role)
    return _create_request(db, claims, "secure_messaging", payload)


@router.post("/self/digital-forms", response_model=PatientPortalRequestOut, status_code=status.HTTP_201_CREATED)
def submit_digital_form(
    payload: PatientPortalRequestCreate,
    db: Session = Depends(get_db),
    claims: dict = Depends(get_current_user_claims),
    current_role: str = Depends(get_current_role),
) -> PatientPortalRequest:
    _patient_only(current_role)
    return _create_request(db, claims, "digital_forms_esign", payload)


@router.get("/{patient_id}", response_model=PatientOut)
def get_patient(patient_id: int, db: Session = Depends(get_db)) -> Patient:
    row = db.get(Patient, patient_id)
    if not row:
        raise HTTPException(status_code=404, detail="Patient not found")
    return row
