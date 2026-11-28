# core module
import discord

#for getting the enviroment variables
import os
from dotenv import load_dotenv

# for commands
from discord.ext import commands

# for random stuff
import random

# get the token from the .env file
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# set the intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

#  initialize the client and bot objects 
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.content.startswith('hello'):
        await message.channel.send('Hello!')

    await bot.process_commands(message)

# 6 sided die roll
@bot.command()
async def d6(ctx):
    roll = random.randint(1,6)
    await ctx.send(f"{ctx.author.mention} has rolled {roll}")

bot.run(TOKEN)
