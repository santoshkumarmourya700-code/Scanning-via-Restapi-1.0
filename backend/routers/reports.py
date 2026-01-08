from fastapi import APIRouter
from datetime import datetime

router = APIRouter()

@router.get("/report")
def report(target: str, data: str):
    return {
        "target": target,
        "time": str(datetime.now()),
        "data": data
    }
