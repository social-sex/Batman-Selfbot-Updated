import random
import aiohttp
import asyncio
import discord
from discord.ext import commands

reacting_alt = False

def load_tokens():
    with open('token.txt', 'r') as f:
        return [token.strip() for token in f.readlines()]

async def react_with_token(token, channel_id, message_id, emoji):
    url = f"https://discord.com/api/v9/channels/{channel_id}/messages/{message_id}/reactions/{emoji}/@me"
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    async with aiohttp.ClientSession() as session:
        await session.put(url, headers=headers)

class MultiAltReact(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.reacting_task = None

    @commands.command()
    async def maltreact(self, ctx, user: discord.User, *, emojis):
        global reacting_alt
        reacting_alt = True

        channel_id = ctx.channel.id
        main_token = load_config()['token']
        alt_tokens = load_tokens()
        tokens = [main_token] + alt_tokens

        emoji_list = [e.strip() for e in emojis.split(",")]
        await ctx.send(f"```ansi\n[35mStarted auto reacting on {user.name}'s messages with different emojis```")
        await ctx.message.delete()

        async def watch_user():
            used_emojis = set()
            while reacting_alt:
                async for message in ctx.channel.history(limit=5):
                    if message.author.id == user.id:
                        available_emojis = list(set(emoji_list) - used_emojis)
                        if not available_emojis:
                            used_emojis.clear()
                            available_emojis = emoji_list.copy()

                        chosen_emoji = random.choice(available_emojis)
                        used_emojis.add(chosen_emoji)

                        await asyncio.gather(*(react_with_token(token, channel_id, message.id, chosen_emoji) for token in tokens))
                        break
                await asyncio.sleep(0.5)

        self.reacting_task = self.bot.loop.create_task(watch_user())

    @commands.command()
    async def maltreactend(self, ctx):
        global reacting_alt
        reacting_alt = False
        if self.reacting_task:
            self.reacting_task.cancel()
            self.reacting_task = None
        await ctx.send("```ansi\n[31mStopped multi alt reacting```")
        await ctx.message.delete()

def load_config():
    import json
    with open('config.json') as f:
        return json.load(f)

def setup(bot):
    bot.add_cog(MultiAltReact(bot))
