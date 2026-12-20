import os

import discord

from yet_another_productivity_bot.bot import YAPB


def main():
    intents = discord.Intents.default()
    client = YAPB(intents=intents)

    token = os.environ["DISCORD_TOKEN"]
    client.run(token)
