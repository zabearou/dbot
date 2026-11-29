# core module
import discord

#for getting the enviroment variables
import os
from dotenv import load_dotenv

# for commands
from discord.ext import commands

# get the token from the .env file
load_dotenv()

# set the intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.message_content = True

#  initialize the client and bot objects 
bot = commands.Bot(command_prefix='!', intents=intents)

# loads the cogs
async def setup_hook() -> None:
    await bot.load_extension("cogs.dice")
    await bot.load_extension("cogs.fun")

# confirmation that it properly logged in
@bot.event
async def on_ready() -> None:
    print(f'We have logged in as {bot.user}')
    print("Loaded commands:", [cmd.name for cmd in bot.commands])
    print("Loaded cogs:", list(bot.cogs.keys()))

# managing commands
@bot.event
async def on_message(message) -> None:
    if message.author == bot.user:
        return

    await bot.process_commands(message)

# finishes loading the cogs
bot.setup_hook = setup_hook 

if __name__ == "__main__":
    TOKEN = os.getenv("DISCORD_TOKEN")
    if not TOKEN:
        raise RuntimeError("DISCORD_TOKEN is not set in .env or enviroment variables")
    bot.run(TOKEN)














