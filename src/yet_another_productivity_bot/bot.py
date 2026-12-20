import discord


class YAPB(discord.Client):
    async def on_ready(self):
        print(f"logged in as {self.user}")
