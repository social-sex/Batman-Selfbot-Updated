import discord
from discord.ext import commands
import yt_dlp
import threading
import os
import pygame
import tkinter as tk
from tkinter import messagebox

MUSIC_FOLDER = "music"
os.makedirs(MUSIC_FOLDER, exist_ok=True)

class MusicPlayerGUI:
    def __init__(self, music_cog):
        self.music_cog = music_cog
        self.root = tk.Tk()
        self.root.title("@kuromi music player 🌙")
        self.root.geometry("300x180")

        self.label = tk.Label(self.root, text="Ready", font=("Arial", 12))
        self.label.pack(pady=10)

        tk.Button(self.root, text="▶️ Play", command=self.play).pack(pady=5)
        tk.Button(self.root, text="⏭ Next", command=self.next).pack(pady=5)
        tk.Button(self.root, text="⏹ Stop", command=self.stop).pack(pady=5)

        self.root.protocol("WM_DELETE_WINDOW", self.stop)
        threading.Thread(target=self.root.mainloop).start()

        pygame.mixer.init()

    def update_label(self, text):
        self.label.config(text=os.path.basename(text))

    def play(self):
        if not pygame.mixer.music.get_busy():
            self.music_cog.play_next_in_queue(self)

    def stop(self):
        pygame.mixer.music.stop()
        self.music_cog.queue.clear()
        self.update_label("Stopped")

    def next(self):
        pygame.mixer.music.stop()
        self.play()

class Music(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.queue = []
        self.gui = None

    @commands.command()
    async def music(self, ctx, action=None, *, url=None):
        if action == "play" and url:
            await ctx.send("```ansi\n[2;36mDownloading and playing music...```")
            threading.Thread(target=self.download_and_play, args=(ctx, url)).start()

        elif action == "stop":
            pygame.mixer.music.stop()
            self.queue.clear()
            if self.gui:
                self.gui.update_label("Stopped")
            await ctx.send("```ansi\n[2;31mPlayback stopped.```")

        elif action == "queue" and url:
            await ctx.send("```ansi\n[2;35mAdded to queue.```")
            threading.Thread(target=self.download_and_queue, args=(ctx, url)).start()

        elif action == "next":
            pygame.mixer.music.stop()
            if self.gui:
                self.gui.play()
            await ctx.send("```ansi\n[2;36mSkipping to next...```")

        else:
            await ctx.send("```ansi\n[2;33m[USAGE] $music play <url>, $music stop, $music queue <url>, $music next```")

    def download_and_play(self, ctx, url):
        file = self.download(url)
        if file:
            self.queue.append(file)
            if not self.gui:
                self.gui = MusicPlayerGUI(self)
            self.play_next_in_queue(self.gui)

    def download_and_queue(self, ctx, url):
        file = self.download(url)
        if file:
            self.queue.append(file)

    def download(self, url):
        try:
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': os.path.join(MUSIC_FOLDER, '%(title)s.%(ext)s'),
                'quiet': True,
                'noplaylist': True,
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                file_name = ydl.prepare_filename(info)
                mp3_file = file_name.replace(".webm", ".mp3").replace(".m4a", ".mp3")
                return mp3_file
        except Exception as e:
            print(f"Download error: {e}")
            return None

    def play_next_in_queue(self, gui):
        if self.queue:
            current_song = self.queue.pop(0)
            gui.update_label(current_song)
            pygame.mixer.music.load(current_song)
            pygame.mixer.music.play()

def setup(bot):
    bot.add_cog(Music(bot))
