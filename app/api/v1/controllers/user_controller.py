from fastapi import Depends
from app.db.session import get_db
from app.services.user_service import UserService
from app.api.v1.schemas.user_schema import UserCreate, UserOut

async def list_users(conn=Depends(get_db)):
    service = UserService(conn)
    rows = await service.list_users()
    return [UserOut(**r) for r in rows]

async def create_user(payload: UserCreate, conn=Depends(get_db)):
    service = UserService(conn)
    user = await service.create_user(payload)
    return UserOut(**user)
