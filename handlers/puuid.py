import os
import aiohttp

async def get_puuid(username: str, tagline: str) -> str | None:
    url = f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{username}/{tagline}"
    headers = { "X-Riot-Token": os.getenv("RIOT_API_KEY") }

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=headers) as res:
            if res.status != 200:
                return f"> Account not found! If correctly entered, ask luca to update API key"
            data = await res.json()
            return data["puuid"]
        