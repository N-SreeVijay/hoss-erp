from fastapi import APIRouter

router = APIRouter(prefix="/radiology", tags=["radiology"])


@router.get("/queue")
def radiology_queue() -> list[dict]:
    return [
        {"patient": "Anita Verma", "scan": "Echo", "urgency": "STAT", "status": "Scheduled"},
        {"patient": "Kavitha Nair", "scan": "Brain MRI", "urgency": "Urgent", "status": "Waiting"},
    ]
