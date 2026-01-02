import discord
from discord.ext import commands
import aiohttp
import requests

NEWS_API_KEY = "pub_5f3320cff5c94c1497cd757b2720dca5"  # Replace with your API key from https://newsdata.io/

class NewsCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def fetch_news(self, query=None, category=None):
        base_url = f"https://newsdata.io/api/1/news?apikey={NEWS_API_KEY}&language=en"
        if query:
            base_url += f"&q={query}"
        if category:
            base_url += f"&category={category}"

        async with aiohttp.ClientSession() as session:
            async with session.get(base_url) as resp:
                if resp.status != 200:
                    return "```diff\n- Failed to fetch news. Try again later.\n```"
                data = await resp.json()

        if not data.get("results"):
            return "```ansi\n[1;31mNo news articles found for that query.\n```"

        msg = "```ansi\n[1;35m╭─[ Latest News Headlines ]───────────╮\n"
        for i, article in enumerate(data["results"][:5], 1):
            title = article["title"].strip()
            source = article.get("source_id", "Unknown").capitalize()
            msg += f"[1;34m│ {i}. [1;37m{title} [1;30m({source})\n"
        msg += "[1;35m╰────────────────────────────────────╯\n```"
        return msg

    @commands.command()
    async def news(self, ctx):
        """Get latest general news headlines"""
        msg = await self.fetch_news()
        await ctx.send(msg)

    @commands.command()
    async def covidnews(self, ctx):
        """Get latest COVID-19 and health-related news"""
        msg = await self.fetch_news(query="covid OR health OR pandemic", category="health")
        await ctx.send(msg)

    @commands.command()
    async def technews(self, ctx):
        """Get latest tech/AI news headlines"""
        msg = await self.fetch_news(query="technology OR AI OR innovation", category="technology")
        await ctx.send(msg)

    @commands.command()
    async def covid(self, ctx, *, country: str = None):
        await ctx.message.delete()
        url = "https://disease.sh/v3/covid-19/all" if not country else f"https://disease.sh/v3/covid-19/countries/{country}"

        try:
            r = requests.get(url)
            data = r.json()

            if "message" in data:
                await ctx.send(f"**Error:** {data['message'].capitalize()}")
                return

            title = "🌍 GLOBAL COVID STATS" if not country else f"🌐 {data['country'].upper()} COVID STATS"

            msg = f"""```ansi
[1;32m{title}
[0m[1;31m• Cases:        [0m[1;37m{data['cases']:,}
[0m[1;31m• Today Cases:  [0m[1;37m{data['todayCases']:,}
[0m[1;31m• Deaths:       [0m[1;37m{data['deaths']:,}
[0m[1;31m• Today Deaths: [0m[1;37m{data['todayDeaths']:,}
[0m[1;32m• Recovered:    [0m[1;37m{data['recovered']:,}
[0m[1;33m• Active:       [0m[1;37m{data['active']:,}
```"""

            await ctx.send(msg)

        except Exception as e:
            await ctx.send(f"**Error fetching COVID data:** `{e}`")

    @commands.command(name='weather')
    async def weather(self, ctx, *, city: str = None):
        if not city:
            await ctx.send("```ansi\n[1;31m[!] Please provide a city name.```")
            return

        try:
            url = f"https://wttr.in/{city}?format=j1"
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as res:
                    if res.status != 200:
                        await ctx.send("```ansi\n[1;31m[✘] Failed to fetch weather.```")
                        return
                    data = await res.json()

            current = data["current_condition"][0]
            area = data["nearest_area"][0]["areaName"][0]["value"]
            region = data["nearest_area"][0]["region"][0]["value"]
            country = data["nearest_area"][0]["country"][0]["value"]
            temp_c = current["temp_C"]
            feels = current["FeelsLikeC"]
            weather = current["weatherDesc"][0]["value"]
            humidity = current["humidity"]
            wind_kmph = current["windspeedKmph"]
            uv = current["uvIndex"]

            msg = f"""```ansi
[1;36m📍 Location: [0m{area}, {region}, {country}
[1;34m🌡️ Temp:      [0m{temp_c}°C (Feels like {feels}°C)
[1;32m🌥️ Weather:   [0m{weather}
[1;35m💧 Humidity:  [0m{humidity}%
[1;33m💨 Wind:      [0m{wind_kmph} km/h
[1;31m☀️ UV Index:  [0m{uv}
```"""
            await ctx.send(msg)

        except Exception as e:
            await ctx.send(f"```diff\n- Error: {str(e)}```")

def setup(bot):
    bot.add_cog(NewsCog(bot))
