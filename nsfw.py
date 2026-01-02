import hashlib
import time
import binascii
from uuid import uuid4
from anime_api.apis import NekosAPI
import asyncio
import json
import json as jsond
import fade
import re
import aiohttp
import warnings
import ast
import requests
import art
import logging
import websockets
import datetime
import hmac # signature checksum
import hashlib
from discord import Forbidden
from datetime import datetime
from datetime import timedelta
import platform
import psutil
from dateutil import parser
from decouple import config
from dhooks import Webhook, Embed
from discord.ext import commands, tasks
from discord.errors import Forbidden, HTTPException
from discord.ext.commands import has_permissions, CheckFailure
from asyncio import sleep
import aiofiles
import math
import base64
import random
import string
import subprocess
import threading
import configparser
from bs4 import BeautifulSoup
from threading import Thread
from tasksio import TaskPool
from html import escape

import requests
from discord.ext import commands, tasks

class Hentai(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(
        name="hentai",
        usage="",
        description="Random hentai"
    )
    async def hrandom(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=hentai", 'message')

    @commands.command(
        name="hentaiass",
        usage="",
        description="Random hentai ass"
    )
    async def hass(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=hass", 'message')

    @commands.command(
        name="ass",
        usage="",
        description="Random ass"
    )
    async def ass(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=ass", 'message')

    @commands.command(
        name="boobs",
        usage="",
        description="Real breasts"
    )
    async def boobs(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=hboobs", 'message')

    @commands.command(
        name="pussy",
        usage="",
        description="Random pussy"
    )
    async def pussy(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=pussy", 'message')

    @commands.command(
        name="4k",
        usage="",
        description="4k NSFW"
    )
    async def fk(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=4k", 'message')

    @commands.command(
        name="cum",
        usage="",
        description="Baby gravy!"
    )
    async def cumm(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=gonewild", 'message')

    @commands.command(
        name="hentaiblowjob",
        usage="",
        description="Self explainable"
    )
    async def blowjob(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=blowjob", 'message')

    @commands.command(
        name="ahegao",
        usage="",
        description="Ahegao"
    )
    async def ahegao(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=gah", 'message')

    @commands.command(
        name="hentaineko",
        usage="",
        description="neko uwu loli"
    )
    async def hneko(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=hneko", 'message')

    @commands.command(name="neko", usage="", description="99% SFW")
    async def neko(self, ctx):
        await self.fetch_and_send_image(ctx, "https://nekobot.xyz/api/image?type=neko", 'message')

    async def fetch_and_send_image(self, ctx, url, key):
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            await ctx.send(data[key])
        except requests.RequestException as e:
            await ctx.send(f"An error occurred while fetching the image: {str(e)}")

def setup(bot):
    bot.add_cog(Hentai(bot))
