import os
from typing import override

import discord
from discord import app_commands

from yet_another_productivity_bot.commands.general.ping import ping
from yet_another_productivity_bot.commands.general.sync import sync
from yet_another_productivity_bot.database import Database


class YAPB(discord.Client):
    @override
    def __init__(self, *, intents, **options):
        super().__init__(intents=intents, **options)
        self.owner_id = int(os.environ["OWNER_ID"])
        self.database = Database()
        self.tree = app_commands.CommandTree(self)

    @override
    async def setup_hook(self):
        await self.database.connect()
        self.tree.add_command(ping)

    async def on_ready(self):
        print(f"logged in as {self.user}")

    async def on_message(self, message: discord.Message):
        if message.author.bot:
            return

        if message.author.id != self.owner_id:
            return

        if self.user is None:
            return

        if message.content.strip() == f"{self.user.mention} sync":
            await sync(self, message)

    @override
    async def close(self):
        try:
            await self.database.close()
        finally:
            await super().close()
