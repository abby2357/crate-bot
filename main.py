import os

import discord
from discord import app_commands
from discord.ext import commands
import logging

import pathlib

from dotenv import load_dotenv

# custom bot class definition; it loads the cogs
class CrateBot(commands.Bot):
    async def setup_hook(self) -> None:
        for file in pathlib.Path("cogs").rglob("*.py"):
            if file.stem.startswith("_"):
                continue
            await self.load_extension(".".join(file.with_suffix("").parts))

# enable logging for discord.py
logging.basicConfig(level=logging.INFO)

# set intents (basically what the bot has permissions to. In this case, add the ability to read user's messages)
intents = discord.Intents.default()
intents.message_content = True
# sync slash commands
async def setup_hook() -> None:  # This function is automatically called before the bot starts
    await bot.tree.sync()   # This function is used to sync the slash commands with Discord it is mandatory if you want to use slash commands

# create the bot
bot = CrateBot(command_prefix=commands.when_mentioned_or("??"), intents=intents)

# bot wake message
@bot.event
async def on_ready() -> None:
    print(f'{bot.user} has risen from the ashes!')

# grab the token from the .env file
load_dotenv()
TOKEN = os.getenv("TOKEN")

bot.run(TOKEN)