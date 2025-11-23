class UserRepository:
    def __init__(self, conn):
        self.conn = conn

    async def get_all(self):
        async with self.conn.cursor() as cur:
            await cur.execute("EXEC sp_get_users")
            rows = await cur.fetchall()
            cols = [c[0] for c in cur.description]
            return [dict(zip(cols, r)) for r in rows]

    async def get_by_email(self, email):
        async with self.conn.cursor() as cur:
            await cur.execute("EXEC sp_get_user_by_email ?", email)
            row = await cur.fetchone()
            if not row: return None
            cols = [c[0] for c in cur.description]
            return dict(zip(cols, row))

    async def create(self, fn, ln, email, password_hash):
        async with self.conn.cursor() as cur:
            sql = """
            DECLARE @NewId INT;
            EXEC sp_create_user @FirstName=?, @LastName=?, @Email=?, @PasswordHash=?, @NewId=@NewId OUTPUT;
            SELECT @NewId as id;
            """
            await cur.execute(sql, (fn, ln, email, password_hash))
            row = await cur.fetchone()
            new_id = row[0]
            await self.conn.commit()
            return {"id": new_id, "first_name": fn, "last_name": ln, "email": email}
