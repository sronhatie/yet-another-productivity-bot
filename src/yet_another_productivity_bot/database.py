import aiosqlite


class Database:
    def __init__(self, path="yapb.db"):
        self.path = path
        self.connection = None

    async def connect(self):
        self.connection = await aiosqlite.connect(self.path)

    async def close(self):
        if self.connection is not None:
            await self.connection.close()
            self.connection = None
