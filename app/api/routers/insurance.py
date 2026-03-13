from fastapi import APIRouter

router = APIRouter(prefix="/insurance", tags=["insurance"])


@router.get("/claims")
def insurance_claims() -> list[dict]:
    return [
        {"claim_id": "CLM-0441", "patient": "Priya Sharma", "provider": "Star Health", "status": "Submitted"},
        {"claim_id": "CLM-0440", "patient": "Kavitha Nair", "provider": "HDFC Ergo", "status": "Review"},
    ]
