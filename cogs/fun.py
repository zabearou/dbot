from discord.ext import commands

class Fun(commands.Cog):
    # Fun commands
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def hello(self, ctx):
        await ctx.reply(f"Hello!")
    
    @commands.command()
    async def reply(self, ctx, *, text: str):
        await ctx.reply(text)
        
    @reply.error
    async def reply_error(self, ctx: commands.Context, error: commands.CommandError):
        if isinstance(error, commands.MissingRequiredArgument):
            await ctx.reply("Please tell me what to say, like `!reply hello there`.")

async def setup(bot):
    await bot.add_cog(Fun(bot))
