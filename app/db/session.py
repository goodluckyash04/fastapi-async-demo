import aioodbc
from app.core.config import settings


DSN = f"DRIVER={{ODBC Driver 18 for SQL Server}};SERVER={settings.SERVER};DATABASE={settings.DATABASE};UID={settings.USERNAME};PWD={settings.PASSWORD};TrustServerCertificate=yes"

async def get_db():
    conn = await aioodbc.connect(dsn=DSN, autocommit=False)
    try:
        yield conn
    finally:
        await conn.close()
