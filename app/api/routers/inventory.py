from fastapi import APIRouter

router = APIRouter(prefix="/inventory", tags=["inventory"])


@router.get("/items")
def inventory_items() -> list[dict]:
    return [
        {"item": "Surgical Gloves (L)", "category": "Consumables", "stock": 2400, "status": "OK"},
        {"item": "IV Cannula 18G", "category": "Consumables", "stock": 180, "status": "Low"},
        {"item": "ECG Machine", "category": "Equipment", "stock": 8, "status": "OK"},
    ]
