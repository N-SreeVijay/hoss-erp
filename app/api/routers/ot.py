from fastapi import APIRouter

router = APIRouter(prefix="/ot", tags=["ot"])


@router.get("/schedule")
def ot_schedule() -> list[dict]:
    return [
        {"ot": "OT-1", "patient": "Priya Sharma", "procedure": "Total Knee Replacement", "status": "Done"},
        {"ot": "OT-3", "patient": "Rajesh Verma", "procedure": "Appendectomy", "status": "Active"},
    ]
