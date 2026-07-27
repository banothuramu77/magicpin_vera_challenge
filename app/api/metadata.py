from fastapi import APIRouter

router = APIRouter()

@router.get("/metadata")
def metadata():
    return {
        "bot_name": "Vera Message Engine",
        "version": "1.0.0",
        "deterministic": True,
        "author": "Banothu Ramu"
    }