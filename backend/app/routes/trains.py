
from fastapi import APIRouter, HTTPException
from app.services.railway_service import fetch_train_data

router = APIRouter(
    prefix="/trains",
    tags=["Trains"]
)

@router.get("/{train_number}")
def get_train(train_number: str):
    try:
        data = fetch_train_data(train_number)
        return data
    except ValueError as error:
        raise HTTPException(status_code=500, detail=str(error))
    except Exception as error:
        raise HTTPException(status_code=502, detail="Railway data provider request failed")
