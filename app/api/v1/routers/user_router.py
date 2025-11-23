from fastapi import APIRouter
from app.api.v1.controllers import user_controller
router = APIRouter(prefix="/users", tags=["users"])

@router.get("/")
async def list_users():
    return await user_controller.list_users()

@router.post("/")
async def create_user(payload):
    return await user_controller.create_user(payload)
