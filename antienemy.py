import discord
from discord.ext import commands
import json
import os
import asyncio
import random

auto_reply_targets = {}
clown_targets = set()
protection_enabled = False
msg_file = 'antienemy_msg.json'

# Ensure message file exists
if not os.path.exists(msg_file):
    with open(msg_file, 'w') as f:
        json.dump([], f)

class AntiEnemy(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.group()
    async def antienemy(self, ctx):
        if ctx.invoked_subcommand is None:
            await ctx.send("""```ansi
[2;35mAnti Enemy Commands Group 
[2;37m$antienemy block <user>       - Block the target
$antienemy clown <user>       - Auto-react to enemy with clown
$antienemy ar <user>          - Auto-reply to target
$antienemy add <messages>     - Add messages for AR
$antienemy arend              - Stop auto-reply
$antienemy protection on/off  - Toggle protection
```""")

    @antienemy.command()
    async def block(self, ctx, user: discord.User):
        try:
            await user.block()
            await ctx.send(f"```ansi\n[2;31mBlocked {user.name}#{user.discriminator}```")
        except Exception as e:
            await ctx.send(f"```ansi\n[2;31mFailed to block: {e}```")

    @antienemy.command()
    async def clown(self, ctx, user: discord.User):
        clown_targets.add(user.id)
        await ctx.send(f"```ansi\n[2;33mClown mode enabled on {user.name}```")

    @antienemy.command()
    async def ar(self, ctx, user: discord.User):
        auto_reply_targets[user.id] = ctx.channel.id
        await ctx.send(f"```ansi\n[2;36mAuto-reply enabled on {user.name}```")

    @antienemy.command(name="arend")
    async def arend(self, ctx):
        auto_reply_targets.clear()
        await ctx.send("```ansi\n[2;31mAuto-reply stopped.```")

    @antienemy.command(name="add")
    async def ar_add(self, ctx, *, messages):
        new_msgs = [m.strip() for m in messages.strip().split("\n") if m.strip()]
        with open(msg_file, 'r+') as f:
            current = json.load(f)
            current.extend(new_msgs)
            f.seek(0)
            json.dump(current, f, indent=2)
        await ctx.send("```ansi\n[2;32mMessages added for auto-reply.```")

    @antienemy.command()
    async def protection(self, ctx, mode):
        global protection_enabled
        if mode.lower() == "on":
            protection_enabled = True
            await ctx.send("```ansi\n[2;35mProtection mode ENABLED```")
        elif mode.lower() == "off":
            protection_enabled = False
            await ctx.send("```ansi\n[2;31mProtection mode DISABLED```")
        else:
            await ctx.send("```ansi\n[2;33mUse $antienemy protection <on/off>```")

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.id == self.bot.user.id:
            return

        # Clown auto-react
        if message.author.id in clown_targets:
            try:
                await message.add_reaction("🤡")
            except:
                pass

        # Auto-reply
        if message.author.id in auto_reply_targets:
            try:
                with open(msg_file, 'r') as f:
                    replies = json.load(f)
                if replies:
                    reply = random.choice(replies)
                    await message.reply(f"{message.author.mention} {reply}")
            except:
                pass

        # Protection (blocks anyone DMing you)
        if protection_enabled and isinstance(message.channel, discord.DMChannel):
            try:
                await message.author.block()
                print(f"Blocked {message.author.name} for DM during protection mode.")
            except:
                pass

def setup(bot):
    bot.add_cog(AntiEnemy(bot))
