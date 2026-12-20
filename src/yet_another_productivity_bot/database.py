import aiosqlite

class Database():
    def __init__(self):
        self.connection = None

    async def connect(self):
        self.connection = await aiosqlite.connect("yapb.db")

    async def close(self):
        if self.connection is not None:
            await self.connection.close()
            self.connection = None
