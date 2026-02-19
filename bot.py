import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot ready: {bot.user}")

@bot.command()
async def hello(ctx):
    await ctx.send("هلا 👋")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong 🏓")
@bot.command()
async def info(ctx):
    user = ctx.author
    await ctx.send(f"اسمك: {user}\nID: {user.id}")
@bot.event
async def on_member_join(member):
    channel = member.guild.system_channel
    if channel:
        await channel.send(f"اهلا {member.mention} 👋")
@bot.command()
async def clear(ctx, amount: int):
    await ctx.channel.purge(limit=amount + 1)

import os
from dotenv import load_dotenv

load_dotenv()

bot.run(os.getenv("TOKEN"))

