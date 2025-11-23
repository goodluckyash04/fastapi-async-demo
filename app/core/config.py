import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    SERVER: str = "localhost"
    DATABASE: str = "MyDb"
    USERNAME: str = "sa"
    PASSWORD: str = "Password123"

    JWT_SECRET: str = "CHANGE_ME"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = f".env.{os.getenv('ENV', 'local')}"
        env_file_encoding = "utf-8"

settings = Settings()
