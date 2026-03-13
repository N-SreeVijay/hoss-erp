from fastapi import APIRouter

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/kpis")
def analytics_kpis() -> dict:
    return {
        "monthly_revenue": 4800000,
        "satisfaction_score": 4.6,
        "avg_length_of_stay_days": 3.8,
        "readmission_rate": 4.2,
    }
