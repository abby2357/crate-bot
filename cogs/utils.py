import os

import discord
from discord import app_commands
from discord.ext import commands
import logging

import pathlib

from dotenv import load_dotenv

class UtilsCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # basic cog info when loading bot
    async def cog_load(self):
        print(f"utils loaded!\n\tContains helpful utility commands")

    # grouping (does nothing on it's own)
    @commands.hybrid_group(fallback="utils", name="utils", description="contains helpful utility commands")
    async def utils(self, ctx: commands.Context):
        await ctx.send("Please use one of the commands that comes with utils")

    # gets the current ping
    @utils.command(name="ping", description="get the current ping")
    async def ping(self, ctx: commands.Context):
        await ctx.send(f"> Pong! {round(self.bot.latency * 1000)} ms")

    # echos the inputted string
    @utils.command(name="echo", description="echos a message")
    @app_commands.describe(message="the message to echo")
    async def echo(self, ctx: commands.Context, message : str):
        await ctx.send(message)
    
    # loads cogs for the bot (or recursively loads all cogs if "all" is passed in)
    @utils.command(name="load_extension", description="loads an extension (or all extensions if extension is \"all\")")
    @app_commands.describe(extension="The name of the cog to load")
    @commands.is_owner()
    async def load_extension(self, ctx: commands.Context, extension : str):
        if extension != "all":
            try:
                await self.bot.load_extension(f"cogs.{extension}")
                await ctx.send(f"{extension} loaded!")
            except commands.ExtensionNotFound:
                await ctx.send("The extension with that name was not found")
            except commands.ExtensionAlreadyLoaded:
                await ctx.send("That extension has already been loaded. Use ??utils reload_extension")
            except commands.ExtensionFailed:
                await ctx.send("The extension crashed (did you forget setup?)")
            except commands.ExtensionError as error:
                await ctx.send(f"An unknown error occured with loading: {error.message}")
        else:
            for file in pathlib.Path("cogs").rglob(".py"):
                if file.stem.startswith("_"):
                    continue
                await self.bot.load_extension(".".join(file.with_suffix("").parts))
            await ctx.send("All extensions loaded!")
    
    # reloads cogs for the bot (or recursively reloads all cogs if "all" is passed in)
    @utils.command(name="reload_extension", description="reloads an extension (or all if extension is \"all\")")
    @app_commands.describe(extension="The name of the extension to reload")
    @commands.is_owner()
    async def reload_extension(self, ctx: commands.Context, extension : str):
        if extension != "all":
            try:
                await self.bot.reload_extension(f"cogs.{extension}")
                await ctx.send(f"{extension} reloaded!")
            except commands.ExtensionNotFound:
                await ctx.send("The extension with that name was not found")
            except commands.ExtensionFailed:
                await ctx.send("The extension crashed (did you forget setup?)")
            except commands.ExtensionError as error:
                await ctx.send(f"An unknown error occured with loading: {error.message}")
        else:
            for file in pathlib.Path("cogs").rglob(".py"):
                if file.stem.startswith("_"):
                    continue
                try:
                    await self.bot.reload_extension(".".join(file.with_suffix("").parts))
                except commands.ExtensionNotLoaded:
                    ctx.send(f"An extension was not loaded: {".".join(file.with_suffix("").parts)}")
    
    # unloads cogs for the bot (does not support "all")
    @utils.command(name="unload_extension", description="unloads an extension")
    @app_commands.describe(extension="The name of the extension to unload")
    @commands.is_owner()
    async def reload_extension(self, ctx: commands.Context, extension : str):
        try:
            await self.bot.unload_extension(f"cogs.{extension}")
            await ctx.send(f"{extension} reloaded!")
        except commands.ExtensionNotFound:
            await ctx.send("The extension with that name was not found")
        except commands.ExtensionNotLoaded:
            await ctx.send("The extension was not loaded")
        except commands.ExtensionError as error:
            await ctx.send(f"An unknown error occured with loading: {error.message}")

    # syncs slash commands
    @commands.command(name="sync")
    @commands.is_owner()
    async def sync(self, ctx: commands.Context):
        await ctx.send(f"Beginning sync")
        synced = await ctx.bot.tree.sync()
        await ctx.send(f"Synced {len(synced)} commands globally")

async def setup(bot):
    await bot.add_cog(UtilsCog(bot))

async def teardown(bot):
    print("!! Utils.py unloaded !!")