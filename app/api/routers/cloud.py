from fastapi import APIRouter

router = APIRouter(prefix="/cloud", tags=["cloud"])


@router.get("/metrics")
def cloud_metrics() -> dict:
    return {
        "uptime": "99.98%",
        "regions": ["Mumbai", "Delhi", "Chennai"],
        "api_calls_24h": 2400000,
        "data_stored_tb": 18.4,
    }
