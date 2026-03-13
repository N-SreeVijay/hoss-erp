from fastapi import APIRouter

router = APIRouter(prefix="/hr", tags=["hr"])


@router.get("/staff")
def hr_staff() -> dict:
    return {
        "total_staff": 342,
        "present": 314,
        "on_leave": 18,
        "absent": 10,
    }
