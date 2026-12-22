import os

import discord

from yet_another_productivity_bot.bot import YAPB


def main():
    token = get_token()

    intents = discord.Intents.default()
    client = YAPB(intents=intents)

    try:
        client.run(token)
    except discord.LoginFailure:
        raise SystemExit("Invalid Discord token. Check your .env file")


def get_token():
    try:
        token = os.environ["DISCORD_TOKEN"].strip()
    except KeyError:
        raise SystemExit("Discord token is missing. Check your .env file")

    if token == "":
        raise SystemExit("Discord token is empty. Check your .env file")

    return token
