import os
import aiohttp
import math
import discord
from handlers.puuid import get_puuid
from urllib.parse import quote


async def handle_stats(username: str, tagline: str) -> str | None:
    puuid = await get_puuid(username, tagline)
    url = f"https://na1.api.riotgames.com/lol/league/v4/entries/by-puuid/{puuid}"
    urlLvl = f"https://na1.api.riotgames.com/lol/summoner/v4/summoners/by-puuid/{puuid}"
    headers = { "X-Riot-Token": os.getenv("RIOT_API_KEY") }
    usernameE = quote(username).replace("%20", "%20")


    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=headers) as res, \
                   session.get(urlLvl, headers=headers) as resvl:

            if res.status != 200 or resvl.status != 200:
                return "> Account not found! If correctly entered, ask luca to update API key"

            # assigning varibales
            data = await res.json()
            datavl = await resvl.json()
            wins = data[0]['wins']
            loss = data[0]['losses']
            winrate =  wins / (wins + loss) * 100
            winrate = math.ceil(winrate)
           

            # roman numeral conversion
            RANK_MAP = {
                "I": "1",
                "II": "2",
                "III": "3",
                "IV": "4",
                "V": "5",
            }
            division = RANK_MAP.get(data[0]['rank'], data[0]['rank'])


            COLOR_MAP = {
                "IRON": ":black_circle:",
                "BRONZE": ":brown_cirlce:",
                "SILVER": ":white_circle:",
                "GOLD": ":yellow_circle:",
                "PLATINUM": ":blue_circle:",
                "EMERALD": ":green_circle:",
                "DIAMOND": ":purple_circle:",
                "MASTERS": ":purple_circle:",
                "GRANDMASTERS": "red_circle",
                "CHALLENGER": ":crown:",
            }
            rankColor = COLOR_MAP.get(data[0]['tier'],data[0]['tier'])
            # winrate emoji
            if (winrate > 50):
                winEmoji = ":arrow_up:"
            else:
                winEmoji = ":arrow_down:"
            # hot streak emoji
            hotStreak = data[0]['hotStreak']
            if (hotStreak == 'true'):
                hotStreak = "On a winning streak :flame:"
            else:
                hotStreak = ""

            pfp = f"https://ddragon.leagueoflegends.com/cdn/16.6.1/img/profileicon/{datavl['profileIconId']}.png"
            
            # embeds op.gg
            embed = discord.Embed(
                title=f"{username} #{tagline}",
                url=f"https://op.gg/lol/summoners/na/{username}-{tagline}",
                color=0x3498db
            )
            embed.set_thumbnail(url=pfp)  
            embed.add_field(name="Level", value=datavl['summonerLevel'], inline=True)
            embed.add_field(name="Rank", value=f"{rankColor} {data[0]['tier'].capitalize()} {division} — {data[0]['leaguePoints']} LP", inline=True)
            embed.add_field(name="Record", value=f"{wins}W {loss}L | {winrate}% {winEmoji}", inline=True)
            if hotStreak:
                embed.add_field(name="", value=hotStreak, inline=False)

            return embed