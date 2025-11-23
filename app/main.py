from fastapi import FastAPI
from app.api.v1.routers.user_router import router as user_router
from app.api.v1.routers.auth_router import router as auth_router

app = FastAPI()

app.include_router(auth_router, prefix="/api/v1")
app.include_router(user_router, prefix="/api/v1")
