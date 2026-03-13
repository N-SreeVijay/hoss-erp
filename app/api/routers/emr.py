from fastapi import APIRouter

router = APIRouter(prefix="/emr", tags=["emr"])


@router.get("/patient/{patient_code}")
def emr_patient_view(patient_code: str) -> dict:
    return {
        "patient_code": patient_code,
        "note": "EMR timeline endpoint ready for detailed records integration.",
    }
