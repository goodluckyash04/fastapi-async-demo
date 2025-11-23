from fastapi import APIRouter
from app.api.v1.controllers.auth_controller import login
from app.api.v1.schemas.auth_schema import LoginRequest
router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login")
async def login_route(payload: LoginRequest):
    return await login(payload)
