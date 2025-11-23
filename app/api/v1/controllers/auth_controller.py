from fastapi import Depends, HTTPException
from app.api.v1.schemas.auth_schema import LoginRequest, Token
from app.db.session import get_db
from app.services.user_service import UserService
from app.core.security import verify_password, create_access_token

async def login(payload: LoginRequest, conn=Depends(get_db)):
    service = UserService(conn)
    user = await service.get_by_email(payload.email)
    if not user:
        raise HTTPException(401, "Invalid credentials")
    if not verify_password(payload.password, user.get("password_hash","")):
        raise HTTPException(401, "Invalid credentials")
    token = create_access_token(str(user["id"]))
    return Token(access_token=token)
