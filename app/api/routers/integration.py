from fastapi import APIRouter

router = APIRouter(prefix="/integration", tags=["integration"])


@router.get("/systems")
def integration_systems() -> list[dict]:
    return [
        {"name": "NHA Ayushman Bharat", "protocol": "HL7 FHIR R4", "status": "Connected"},
        {"name": "Razorpay", "protocol": "REST v2", "status": "Connected"},
        {"name": "IoT Patient Monitors", "protocol": "MQTT", "status": "Offline"},
    ]
