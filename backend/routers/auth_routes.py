from fastapi import APIRouter
from auth import create_token

router = APIRouter(prefix="/auth")

@router.post("/login")
def login(username: str):
    token = create_token({"user": username})
    return {"token": token}
