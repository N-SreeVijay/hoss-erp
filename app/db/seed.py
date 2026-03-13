from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.auth_utils import hash_password
from app.models.appointment import Appointment
from app.models.auth_user import AuthUser
from app.models.audit_log import AuditLog
from app.models.emergency_case import EmergencyCase
from app.models.invoice import Invoice
from app.models.lab_order import LabOrder
from app.models.patient import Patient
from app.models.prescription import Prescription
from app.models.user import User


def seed_data(db: Session) -> None:
    account_specs = [
        {
            "full_name": "Super Admin",
            "email": "admin@medicore.local",
            "password": "admin123",
            "primary_role": "super_admin",
            "allowed_roles": "super_admin,admin,doctor,nurse,receptionist,pharmacist,lab_technician,radiology_technician,billing_staff,insurance_coordinator,inventory_manager,ot_manager,emergency_staff,hr_manager,analyst,auditor,security_officer,integration_admin",
        },
        {"full_name": "Role Admin", "email": "admin.role@medicore.local", "password": "adminrole123", "primary_role": "admin", "allowed_roles": "admin"},
        {"full_name": "Dr. Rajan Pillai", "email": "rajan@medicore.local", "password": "doctor123", "primary_role": "doctor", "allowed_roles": "doctor"},
        {"full_name": "Nurse Sunitha K", "email": "sunitha@medicore.local", "password": "nurse123", "primary_role": "nurse", "allowed_roles": "nurse"},
        {"full_name": "Reema Chandra", "email": "reema@medicore.local", "password": "reception123", "primary_role": "receptionist", "allowed_roles": "receptionist"},
        {"full_name": "Pharmacist User", "email": "pharmacist@medicore.local", "password": "pharmacy123", "primary_role": "pharmacist", "allowed_roles": "pharmacist"},
        {"full_name": "Lab Technician User", "email": "labtech@medicore.local", "password": "labtech123", "primary_role": "lab_technician", "allowed_roles": "lab_technician"},
        {"full_name": "Radiology Technician User", "email": "radiology@medicore.local", "password": "radiology123", "primary_role": "radiology_technician", "allowed_roles": "radiology_technician"},
        {"full_name": "Billing Staff User", "email": "billing@medicore.local", "password": "billing123", "primary_role": "billing_staff", "allowed_roles": "billing_staff"},
        {"full_name": "Insurance Coordinator User", "email": "insurance@medicore.local", "password": "insurance123", "primary_role": "insurance_coordinator", "allowed_roles": "insurance_coordinator"},
        {"full_name": "Inventory Manager User", "email": "inventory@medicore.local", "password": "inventory123", "primary_role": "inventory_manager", "allowed_roles": "inventory_manager"},
        {"full_name": "OT Manager User", "email": "otmanager@medicore.local", "password": "otmanager123", "primary_role": "ot_manager", "allowed_roles": "ot_manager"},
        {"full_name": "Emergency Staff User", "email": "er@medicore.local", "password": "emergency123", "primary_role": "emergency_staff", "allowed_roles": "emergency_staff"},
        {"full_name": "HR Manager User", "email": "hr@medicore.local", "password": "hr123", "primary_role": "hr_manager", "allowed_roles": "hr_manager"},
        {"full_name": "Analyst User", "email": "analyst@medicore.local", "password": "analyst123", "primary_role": "analyst", "allowed_roles": "analyst"},
        {"full_name": "Auditor User", "email": "auditor@medicore.local", "password": "auditor123", "primary_role": "auditor", "allowed_roles": "auditor"},
        {"full_name": "Security Officer User", "email": "security@medicore.local", "password": "security123", "primary_role": "security_officer", "allowed_roles": "security_officer"},
        {"full_name": "Integration Admin User", "email": "integration@medicore.local", "password": "integration123", "primary_role": "integration_admin", "allowed_roles": "integration_admin"},
        {"full_name": "Patient User", "email": "patient@medicore.local", "password": "patient123", "primary_role": "patient", "allowed_roles": "patient"},
    ]

    existing = {u.email: u for u in db.scalars(select(AuthUser)).all()}
    for spec in account_specs:
        row = existing.get(spec["email"])
        if row is None:
            row = AuthUser(
                full_name=spec["full_name"],
                email=spec["email"],
                password_hash=hash_password(spec["password"]),
                primary_role=spec["primary_role"],
                allowed_roles=spec["allowed_roles"],
                is_active=True,
            )
            db.add(row)
            continue

        row.full_name = spec["full_name"]
        row.password_hash = hash_password(spec["password"])
        row.primary_role = spec["primary_role"]
        row.allowed_roles = spec["allowed_roles"]
        row.is_active = True

    db.commit()

    portal_patient = db.scalar(select(Patient).where(Patient.full_name == "Patient User"))
    if portal_patient is None:
        db.add(
            Patient(
                patient_code="P-00500",
                full_name="Patient User",
                gender="Other",
                blood_group="O+",
                admission_type="Outpatient",
                department="Family Medicine",
                assigned_doctor="Dr. Rajan",
                status="Active",
            )
        )
        db.commit()

    has_patients = db.scalar(select(Patient.id).limit(1))
    if has_patients:
        return

    users = [
        User(full_name="Dr. Rajan Pillai", email="rajan@medicore.local", role="Doctor", department="Cardiology", is_active=True, mfa_enabled=True),
        User(full_name="Nurse Sunitha K", email="sunitha@medicore.local", role="Nurse", department="ICU", is_active=True, mfa_enabled=True),
        User(full_name="Reema Chandra", email="reema@medicore.local", role="Receptionist", department="Front Desk", is_active=True, mfa_enabled=False),
    ]
    patients = [
        Patient(patient_code="P-00482", full_name="Rahul Mehta", gender="Male", blood_group="A+", admission_type="Inpatient", department="Cardiology", assigned_doctor="Dr. Rajan", status="Admitted"),
        Patient(patient_code="P-00481", full_name="Priya Sharma", gender="Female", blood_group="B+", admission_type="Inpatient", department="Orthopedics", assigned_doctor="Dr. Anil", status="Admitted"),
        Patient(patient_code="P-00480", full_name="Anita Verma", gender="Female", blood_group="AB+", admission_type="Emergency", department="ICU", assigned_doctor="Dr. Mala", status="Critical"),
    ]
    appointments = [
        Appointment(patient_name="Rahul Mehta", doctor_name="Dr. Rajan", department="Cardiology", appointment_time=datetime(2026, 3, 13, 9, 0), appointment_type="Follow-up", status="Done"),
        Appointment(patient_name="Priya Sharma", doctor_name="Dr. Anil", department="Orthopedics", appointment_time=datetime(2026, 3, 13, 9, 30), appointment_type="Consult", status="Done"),
    ]
    lab_orders = [
        LabOrder(order_code="LAB-8824", patient_name="Anita Verma", test_name="Troponin I + CK-MB", ordered_by="Dr. Mala", status="Complete", result_flag="Critical"),
        LabOrder(order_code="LAB-8823", patient_name="Rahul Mehta", test_name="CBC + Lipid Panel", ordered_by="Dr. Rajan", status="Complete", result_flag="Abnormal"),
    ]
    prescriptions = [
        Prescription(rx_code="Rx-1044", patient_name="Rahul Mehta", drug_name="Atorvastatin 40mg", status="Dispensed"),
        Prescription(rx_code="Rx-1043", patient_name="Anita Verma", drug_name="Aspirin + Heparin", status="Processing"),
    ]
    invoices = [
        Invoice(invoice_code="INV-2248", patient_name="Rahul Mehta", services="Consultation + Echo", amount=8400, status="Paid"),
        Invoice(invoice_code="INV-2247", patient_name="Priya Sharma", services="Surgery + 3d Stay", amount=48000, status="Insurance"),
    ]
    emergencies = [
        EmergencyCase(patient_name="Anita Verma", condition="STEMI", priority="P1 Critical", status="Active"),
        EmergencyCase(patient_name="Unknown Male ~40", condition="RTA Trauma", priority="P1 Critical", status="Active"),
    ]
    logs = [
        AuditLog(actor="Dr. Rajan Pillai", action="Viewed EMR P-00480", module="EMR", risk="Low", ip_address="192.168.1.42"),
        AuditLog(actor="Unknown", action="Failed login x3", module="Auth", risk="High", ip_address="203.88.44.12"),
    ]

    db.add_all(users + patients + appointments + lab_orders + prescriptions + invoices + emergencies + logs)
    db.commit()
