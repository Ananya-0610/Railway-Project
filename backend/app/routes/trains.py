
from fastapi import APIRouter

router = APIRouter(
    prefix="/trains",
    tags=["Trains"]
)

@router.get("/")
def get_trains():
    return {
        "message": "Train routes are ready"
    }
