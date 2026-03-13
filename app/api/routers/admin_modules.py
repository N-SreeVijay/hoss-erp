from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/analytics")
def analytics_stub() -> dict:
    return {"message": "Analytics route online", "monthly_revenue": 4800000}


@router.get("/security")
def security_stub() -> dict:
    return {"message": "Security route online", "blocked_ips": 7}


@router.get("/integrations")
def integrations_stub() -> dict:
    return {"message": "Integrations route online", "active_integrations": 8}


@router.get("/hr")
def hr_stub() -> dict:
    return {"message": "HR route online", "total_staff": 342}
