from fastapi import APIRouter

router = APIRouter()


@router.post("/tick")
def tick(data: dict):
    return {
        "accepted": True,
        "actions": [],
        "message": "Tick processed successfully."
    }