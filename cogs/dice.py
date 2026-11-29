import random
from discord.ext import commands

class Dice(commands.Cog):
    # A simple cog for doing arbitary dice rolls
    def __init__(self, bot):
        self.bot = bot
    
    # simple dice with variable maximum
    @commands.command()
    async def dice(self, ctx, max: int = 6):
        if max<=0:
            await ctx.reply("The input must be greater then 0")
            return

        roll = random.randint(1,max)
        await ctx.reply(f"You rolled {roll}")

    @dice.error
    async def dice_error(self, ctx: commands.Context, error: commands.CommandError):
        if isinstance(error, commands.BadArgument):
            await ctx.reply("Please enter a whole number greater than 0, like `!dice 20`.")

async def setup(bot):
    await bot.add_cog(Dice(bot))
