from app.repository.user_repo import UserRepository
from app.core.security import hash_password

class UserService:
    def __init__(self, conn):
        self.repo = UserRepository(conn)

    async def list_users(self):
        return await self.repo.get_all()

    async def create_user(self, payload):
        password_hash = hash_password(payload.password)
        return await self.repo.create(payload.first_name, payload.last_name, payload.email, password_hash)

    async def get_by_email(self, email):
        return await self.repo.get_by_email(email)
