import discord

from typing import override

from yet_another_productivity_bot.database import Database


class YAPB(discord.Client):
    @override
    def __init__(self, *, intents, **options):
        super().__init__(intents=intents, **options)
        self.database = Database()

    @override
    async def setup_hook(self):
        await self.database.connect()

    async def on_ready(self):
        print(f"logged in as {self.user}")

    @override
    async def close(self):
        try:
            await self.database.close()
        finally:
            await super().close()
