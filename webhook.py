import discord
from discord.ext import commands
import asyncio
import random
import aiohttp

class Webhook(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.webhooks = []
        self.delay = 1
        self.name = "Webhook"

    @commands.group(invoke_without_command=True)
    async def whook(self, ctx):
        if ctx.invoked_subcommand is None:
            await ctx.send("""```ansi
[2;35mWebhook Menu
[2;37m$whook all                - Create webhooks in all text channels
$whook sendall <amount> <msg> - Send message from all webhooks
$whook delay <seconds>      - Set delay between messages
$whook delall               - Delete all created webhooks
$whook memeall              - Send random memes from webhooks
$whook name <name>          - Set webhook name
```""")

    @whook.command()
    async def all(self, ctx):
        self.webhooks.clear()
        created = 0
        for channel in ctx.guild.text_channels:
            try:
                wh = await channel.create_webhook(name=self.name)
                self.webhooks.append(wh)
                created += 1
            except:
                pass
        await ctx.send(f"```ansi\n[2;32mCreated {created} webhooks.```")

    @whook.command()
    async def memeall(self, ctx):
        await ctx.send("```ansi\n[2;34mFetching memes and sending via webhooks...```")
        async with aiohttp.ClientSession() as session:
            for wh in self.webhooks:
                try:
                    async with session.get("https://meme-api.com/gimme") as resp:
                        if resp.status == 200:
                            data = await resp.json()
                            meme_url = data['url']
                            title = data['title']
                            await wh.send(content=f"**{title}**\n{meme_url}", username=self.name)
                            await asyncio.sleep(self.delay)
                except Exception as e:
                    continue
        await ctx.send("```ansi\n[2;32mDone sending memes from all webhooks.```")

    @whook.command()
    async def delay(self, ctx, seconds: int):
        self.delay = seconds
        await ctx.send(f"```ansi\n[2;33mDelay set to {seconds} seconds```")

    @whook.command()
    async def delall(self, ctx):
        deleted = 0
        for wh in self.webhooks:
            try:
                await wh.delete()
                deleted += 1
            except:
                pass
        self.webhooks.clear()
        await ctx.send(f"```ansi\n[2;31mDeleted {deleted} webhooks.```")

    @whook.command()
    async def name(self, ctx, *, newname):
        self.name = newname
        await ctx.send(f"```ansi\n[2;36mWebhook name set to: {self.name}```")

def setup(bot):
    bot.add_cog(Webhook(bot))
