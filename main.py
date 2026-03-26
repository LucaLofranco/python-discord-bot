import discord
from dotenv import load_dotenv
import os
from handlers.puuid import get_puuid
from handlers.stats import handle_stats

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

bot = discord.Bot(intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.slash_command(name="test", description="Basic command")
async def test(ctx):
    await ctx.defer()
    await ctx.respond("hello world 👋")

@bot.slash_command(name="puuid", description="Grabs your PUUID from Riot")
async def puuid(
    ctx,
    username: discord.Option(str, "Your Riot username", required=True),
    tagline: discord.Option(str, "Your Riot tagline (without the #)", required=True)
):
    await ctx.defer()
    result = await get_puuid(username, tagline)
    await ctx.respond(result)

@bot.slash_command(name="stats", description="shows profile stats")
async def stats(
    ctx,
    username: discord.Option(str, "Your Riot username", required=True),
    tagline: discord.Option(str, "Your Riot tagline (without the #)", required=True)
):
    await ctx.defer()
    result = await handle_stats(username, tagline)
    if isinstance(result, str):
        await ctx.respond(result)
    else:
        await ctx.respond(embed=result)

bot.run(os.getenv("DISCORD_TOKEN"))