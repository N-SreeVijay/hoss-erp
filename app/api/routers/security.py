from fastapi import APIRouter

router = APIRouter(prefix="/security", tags=["security"])


@router.get("/status")
def security_status() -> dict:
    return {
        "security_score": "A+",
        "failed_logins_24h": 18,
        "blocked_ips": 7,
        "active_sessions": 124,
    }
