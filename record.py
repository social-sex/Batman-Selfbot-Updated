import discord
from discord.ext import commands
import pyautogui
import cv2
import numpy as np
import os
from datetime import datetime

class Recorder(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.recording = False
        self.output_path = "recordings"
        os.makedirs(self.output_path, exist_ok=True)
        self.last_file = None

    @commands.command()
    async def record(self, ctx):
        if self.recording:
            await ctx.send("```Already recording```")
            return

        await ctx.send("```Started recording.```")
        self.recording = True

        screen_size = (854, 480)  # 480p
        fps = 20
        fourcc = cv2.VideoWriter_fourcc(*"XVID")
        filename = f"record_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
        path = os.path.join(self.output_path, filename)
        self.last_file = path

        out = cv2.VideoWriter(path, fourcc, fps, screen_size)

        while self.recording:
            img = pyautogui.screenshot()
            frame = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
            frame = cv2.resize(frame, screen_size)
            out.write(frame)
        
        out.release()
        await ctx.send("```Recording stopped```")

    @commands.command()
    async def stoprecord(self, ctx):
        if not self.recording:
            await ctx.send("```Not recording currently.```")
            return

        self.recording = False

    @commands.command()
    async def recordpaste(self, ctx):
        if not self.last_file or not os.path.exists(self.last_file):
            await ctx.send("```No recording found.```")
            return

        try:
            await ctx.send(file=discord.File(self.last_file))
        except Exception as e:
            await ctx.send(f"```Failed to send video: {e}```")

def setup(bot):
    bot.add_cog(Recorder(bot))
