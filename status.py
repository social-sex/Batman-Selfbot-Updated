import discord
from discord.ext import commands, tasks
import random
import asyncio
import aiohttp

class AutoStatus(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.autostatus_task = None
        self.running = False

    async def set_custom_status(self, text):
        url = "https://discord.com/api/v9/users/@me/settings"
        headers = {
            "Authorization": self.bot.http.token,
            "Content-Type": "application/json"
        }
        payload = {
            "custom_status": {
                "text": text
            }
        }

        async with aiohttp.ClientSession() as session:
            async with session.patch(url, headers=headers, json=payload) as resp:
                return resp.status in (200, 204)

    @commands.command(name="autostatus")
    async def start_autostatus(self, ctx, delay: int = 5):
        """Start rotating custom statuses from status.txt"""
        await ctx.message.delete()

        if self.running:
            await ctx.send("```AutoStatus is already running```", delete_after=5)
            return

        try:
            with open("status.txt", "r", encoding="utf-8") as f:
                statuses = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            await ctx.send("```status.txt not found.```", delete_after=5)
            return

        if not statuses:
            await ctx.send("```status.txt is empty.```", delete_after=5)
            return

        self.running = True

        async def loop_status():
            while self.running:
                for status in statuses:
                    if not self.running:
                        break
                    success = await self.set_custom_status(status)
                    if not success:
                        print(f"Failed to set status: {status}")
                    await asyncio.sleep(delay)

        self.autostatus_task = asyncio.create_task(loop_status())
        await ctx.send(f"```AutoStatus started```", delete_after=5)

    @commands.command(name="stopautostatus")
    async def stop_autostatus(self, ctx):
        """Stop rotating custom statuses"""
        await ctx.message.delete()

        if not self.running:
            await ctx.send("```AutoStatus is not running.```", delete_after=5)
            return

        self.running = False
        if self.autostatus_task:
            self.autostatus_task.cancel()
            self.autostatus_task = None

        await ctx.send("```AutoStatus stopped.```", delete_after=5)

    @commands.command(name="setstatus")
    async def set_custom_status(self, ctx, *, status_text: str):
        """Set a pure custom status."""
        await ctx.message.delete()

        url = "https://discord.com/api/v9/users/@me/settings"
        headers = {
            "Authorization": self.bot.http.token,
            "Content-Type": "application/json"
        }
        payload = {
            "custom_status": {
                "text": status_text
            }
        }

        async with aiohttp.ClientSession() as session:
            async with session.patch(url, headers=headers, json=payload) as resp:
                if resp.status in (200, 204):
                    await ctx.send(f"```status set to: {status_text}```", delete_after=5)
                else:
                    await ctx.send(f"```Failed to set status. HTTP {resp.status}```", delete_after=5)

def setup(bot):
    bot.add_cog(AutoStatus(bot))
