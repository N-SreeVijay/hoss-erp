from fastapi import APIRouter

router = APIRouter(prefix="/ai", tags=["ai"])


@router.post("/diagnosis")
def ai_diagnosis(payload: dict) -> dict:
    text = payload.get("text", "")
    return {
        "input": text,
        "primary": {"name": "STEMI", "confidence": 0.94},
        "secondary": [{"name": "NSTEMI / Unstable Angina", "confidence": 0.31}],
    }
