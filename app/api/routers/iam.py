from fastapi import APIRouter

router = APIRouter(prefix="/iam", tags=["iam"])


@router.get("/roles")
def iam_roles() -> list[dict]:
    return [
        {"role": "Super Admin", "users": 2, "level": "Full"},
        {"role": "Doctor", "users": 48, "level": "Clinical"},
        {"role": "Nurse", "users": 86, "level": "Ward"},
    ]
