# Yet Another Productivity Bot (YAPB)

one more discord bot made using [discord.py](https://discordpy.readthedocs.io/en/stable/)

## Motivation

id like to do little stuff every day, yet i can't get myself to do anything. so mayhaps this will help me out, who knows.

also most things urge you and like yes this will just be a bot where you either complete a task or you dont, u wont be bashed for not completing a task. 

## Vision

a discord bot where you can add your tasks anytime and label them based on their difficulty and type.

haven't really thought of the logic yet, but it would be great if everyday you get an easier task to do first and if you want to do something else youd get a more difficult one. and like based on the same type maybe? so you don't end up having to work on 2 different projects or whatnot. 

my goal is to make this highly customizable i guess. 

future plans are in [docs/roadmap.md](docs/roadmap.md)

## How to run

### Prerequisites

- [uv](https://docs.astral.sh/uv/)
- a bot created through the [Discord Developer Portal](https://discord.com/developers/applications)

### Setup

clone the repository:

```bash
git clone https://github.com/sronhatie/yet-another-productivity-bot.git
cd yet-another-productivity-bot
```

install the dependencies:

```bash
uv sync
```

create a `.env` file based on `.env.example` and set `DISCORD_TOKEN` to your bot's token.

NEVER share the .env file or your bot token.

you can get the bot token in the `bot` tab inside [Discord Developer Portal](https://discord.com/developers/applications)

invite the bot to your Discord server with the following permissions:

- view channels
- send messages
- embed links

### Running the bot

to get the bot running type this in the root directory:

```bash
uv run --env-file .env yapb
```

to stop the bot, press `Ctrl+C`
