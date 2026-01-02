# go to line 382 to add webhook url btw

import os
import ctypes
import discord
from discord.ext import commands
import os
import json
import random
import string
import aiohttp
import sys
import asyncio
import base64
import colorama
from colorama import Fore
from pystyle import *
import ctypes
import datetime
import subprocess
import pyautogui
import glob
import threading
import random
import string
import os
import tls_client
import asyncio
from colorama import Fore, Style
from itertools import cycle
import subprocess
import cv2
import numpy as np
from PIL import ImageGrab
import time
import glob
import shutil
import sounddevice as sd
import soundfile as sf
import pyaudio
import wave
import urllib.parse
import tracemalloc
import yt_dlp
from pydub import AudioSegment
import requests
import io
from pydub.playback import _play_with_simpleaudio as play_audio
import itertools
import platform
import locale
from rich.console import Console
from rich.panel import Panel
from rich.align import Align
import mss
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from random import randint, choice, uniform
from tls_client import Session
import aiofiles
import re
import phonenumbers
from phonenumbers import geocoder, carrier, NumberParseException



AudioSegment.converter

tracemalloc.start()

def load_tokens(file_path='token.txt'):
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            return [line.strip() for line in f if line.strip()]
    return []
tokens = load_tokens()

def get_live_build_number():
    try:
        files = extract_asset_files()
        for file in files:
            build_url = f"https://discord.com{file}"
            response = requesters.get(build_url)
            if "buildNumber" in response.text:
                build_number = response.text.split('build_number:"')[1].split('"')[0]
                return int(build_number)
        return None
    except Exception as e:
        return None


cached_xsuper = None

def getxsuper():
    global cached_xsuper
    if cached_xsuper:
        return cached_xsuper
    os = platform.system()
    browser = "Discord Client"
    osarch = platform.architecture()[0]
    if osarch == '64bit':
        osarch = 'x64'
    elif osarch == '32bit':
        osarch = 'x32'
    current_locale = locale.getdefaultlocale()[0]
    try:
        syslocale = current_locale.replace("_", "-")
    except:
        syslocale = "en-GB"
    osver = platform.version()
    cbuild = get_live_build_number()
    x = {"os":os,"client_build_number":cbuild, "os_version":osver, "system_locale":syslocale,"browser":browser}
    json_str = json.dumps(x)
    xsuper = base64.b64encode(json_str.encode()).decode()
    cached_xsuper = xsuper
    return xsuper


autofill_active = False
gc_tasks = {}
manual_message_ids = set()
kill_tasks = {}
autoreply_tasks = {}
arm_tasks = {}
outlast_tasks = {}
status_changing_task = None
bold_mode = False
cord_user = False
cord_mode = False
console = Console()
pl_task = None
autopress_messages = {}
autopress_status = {}
autoreact_users = {}
dreact_users = {} 
autokill_messages = {}
autokill_status = {}
auto_react_targets = {}
alt_react_targets = {}
death_tasks = {}
untouchable_tasks = {}
gc_name_counter = {}
song_queue = []
current_playback = None
paused = False
ugc_task = None
unused_names = []  # Will reset from self_gcname if empty
ldr_task = None
ldr_tasks = {}  
protection_running = False
protection_messages = []
protection_groupchat = []
protection_tasks = {}
afk_checking = False
stopper = False

intents = discord.Intents.all()
bot = commands.Bot(command_prefix='$', self_bot=True, intents=intents)
bot.remove_command('help')

def load_cogs():
    try:
        bot.load_extension('help')
        print(f"{Fore.GREEN}[SUCCESS] Help cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load help cog: {str(e)}")

    try:
        bot.load_extension('event_react')
        print(f"{Fore.GREEN}[SUCCESS] Event react cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load event react cog: {str(e)}")

    try:
        bot.load_extension('host')
        print(f"{Fore.GREEN}[SUCCESS] Host cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load host cog: {str(e)}")

    try:
        bot.load_extension('profile')
        print(f"{Fore.GREEN}[SUCCESS] Profile cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load profile cog: {str(e)}")

    try:
        bot.load_extension('groupchat')
        print(f"{Fore.GREEN}[SUCCESS] GroupChat cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load groupchat cog: {str(e)}")

    try:
        bot.load_extension('reload')
        print(f"{Fore.GREEN}[SUCCESS] Reload cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load reload cog: {str(e)}")

    try:
        bot.load_extension('antilog')
        print(f"{Fore.GREEN}[SUCCESS] Antilog cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load antilog cog: {str(e)}")

    try:
        bot.load_extension('minicord')
        print(f"{Fore.GREEN}[SUCCESS] Minicord cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load minicord cog: {str(e)}")

    try:
        bot.load_extension('owohunt')
        print(f"{Fore.GREEN}[SUCCESS] OwO Hunt cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load OwO Hunt cog: {str(e)}")

    try:
        bot.load_extension('nuke')
        print(f"{Fore.GREEN}[SUCCESS] Nuke cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load Nuke cog: {str(e)}")

    try:
        bot.load_extension('server_protection')
        print(f"{Fore.GREEN}[SUCCESS] Server Protection cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load Server Protection cog: {str(e)}")

    try:
        bot.load_extension('voice')
        print(f"{Fore.GREEN}[SUCCESS] Voice cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load Voice cog: {str(e)}")

    try:
        bot.load_extension('status')
        print(f"{Fore.GREEN}[SUCCESS] Status cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load Status cog: {str(e)}")

    try:
        bot.load_extension('nsfw')
        print(f"{Fore.GREEN}[SUCCESS] Nsfw cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load Nsfw cog: {str(e)}")

    try:
        bot.load_extension('pc')
        print(f"{Fore.GREEN}[SUCCESS] Pc cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load Pc cog: {str(e)}")

    try:
        bot.load_extension('gcname')
        print(f"{Fore.GREEN}[SUCCESS] Gcname cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load Gcname cog: {str(e)}")

    try:
        bot.load_extension('news')
        print(f"{Fore.GREEN}[SUCCESS] News cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load news cog: {str(e)}")

    try:
        bot.load_extension('utils')
        print(f"{Fore.GREEN}[SUCCESS] Utils cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load Utils cog: {str(e)}")

    try:
        bot.load_extension('record')
        print(f"{Fore.GREEN}[SUCCESS] Record cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load record cog: {str(e)}")

    try:
        bot.load_extension('antienemy')
        print(f"{Fore.GREEN}[SUCCESS] AntiEnemy cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load Antienemy cog: {str(e)}")

    try:
        bot.load_extension('webhook')
        print(f"{Fore.GREEN}[SUCCESS] Webhook cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load Webhook cog: {str(e)}")

    try:
        bot.load_extension('music')
        print(f"{Fore.GREEN}[SUCCESS] Music cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load music cog: {str(e)}")
        
    try:
        bot.load_extension('pack')
        print(f"{Fore.GREEN}[SUCCESS] Pack cog loaded successfully")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to load pack cog: {str(e)}")


HELP_PATH = "help.py"
help_process = None


def generate_key(length=8):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def load_config(file_path='config.json'):
    with open(file_path, 'r') as f:
        return json.load(f)

def save_config(config, file_path='config.json'):
    with open(file_path, 'w') as f:
        json.dump(config, f, indent=4)

async def send_webhook(webhook_url, content, bot_name):
    try:
        async with aiohttp.ClientSession() as session:
            webhook = discord.Webhook.from_url(webhook_url, adapter=discord.AsyncWebhookAdapter(session))
            embed = discord.Embed(
                title="777",
                description=f"Key for **777**: ```{content}```",
                color=0x00ff00
            )
            await webhook.send(embed=embed)
            print(f"{Fore.RESET}[SUCCESS] Webhook sent successfully")
            return True
    except discord.HTTPException as e:
        print(f"{Fore.RED}[ERROR] HTTP Error sending webhook: {str(e)}")
        return False
    except discord.InvalidArgument as e:
        print(f"{Fore.RED}[ERROR] Invalid webhook URL: {str(e)}")
        return False
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Failed to send webhook: {str(e)}")
        return False
        
security_key = None
verified = True

def require_password():
    async def predicate(ctx):
        global verified
        config = load_config()
        
        if not verified:
            if not config['password']:
                await ctx.send("Please enter the security key using `$verify <key>`")
                return False
            elif config['password'] != security_key:
                await ctx.send("nice try skid lolol")
                sys.exit()
            
        return True
    return commands.check(predicate)

def is_hosted_instance():
    return os.path.exists("hosted_instance.flag")

def check_hosted_permission():
    async def predicate(ctx):
        if is_hosted_instance() and ctx.command.name in [
            "rape", "massrole", "massroledel", "masschannel", 
            "swat", "death", "kill", "untouchable",
            "testimony", "gcss", "ugc"
        ]:
            await ctx.send("```This command is restricted in hosted instances```")
            return False
        return True
    return commands.check(predicate)


def loads_tokens(file_path='token.txt'):
    with open(file_path, 'r') as file:
        tokens = file.readlines()
    return [token.strip() for token in tokens if token.strip()]


TOKEN_FILE_PATH = "token.txt"
tokens = load_tokens()

ALLOWED_WEBHOOKS = [
    "",
    "",
    ""
]
class TokenJoiner:
    def __init__(self):
        self.joined_tokens_lock = threading.Lock()
        self.client = tls_client.Session(
            client_identifier="chrome112",
            random_tls_extension_order=True
        )
        self.tokens = []
        self.proxies = []
        self.joined_count = 0
        self.not_joined_count = 0
        self.done_event = threading.Event()

    def headers(self, token: str):
        return {
            'authority': 'discord.com',
            'accept': '*/*',
            'accept-language': 'it-IT,it;q=0.9,en-US;q=0.8,en;q=0.7',
            'authorization': token,
            'content-type': 'application/json',
            'origin': 'https://discord.com',
            'sec-ch-ua': '"Chromium";v="112", "Google Chrome";v="112", "Not:A-Brand";v="99"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36',
            'x-context-properties': 'eyJsb2NhdGlvbiI6IkpvaW4gR3VpbGQiLCJsb2NhdGlvbl9ndWlsZF9pZCI6IjExMDQzNzg1NDMwNzg2Mzc1OTEiLCJsb2NhdGlvbl9jaGFubmVsX2lkIjoiMTEwNzI4NDk3MTkwMDYzMzIzMCIsImxvY2F0aW9uX2NoYW5uZWxfdHlwZSI6MH0=',
            'x-debug-options': 'bugReporterEnabled',
            'x-discord-locale': 'en-GB',
            'x-super-properties': 'eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiQ2hyb21lIiwiZGV2aWNlIjoiIiwic3lzdGVtX2xvY2FsZSI6Iml0LUlUIiwiYnJvd3Nlcl91c2VyX2FnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzEyMC4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiYnJvd3Nlcl92ZXJzaW9uIjoiMTIwLjAuMC4wIiwib3NfdmVyc2lvbiI6IjEwIiwicmVmZXJyZXIiOiIiLCJyZWZlcnJpbmdfZG9tYWluIjoiIiwicmVmZXJyZXJfY3VycmVudCI6IiIsInJlZmVycmluZ19kb21haW5fY3VycmVudCI6IiIsInJlbGVhc2VfY2hhbm5lbCI6InN0YWJsZSIsImNsaWVudF9idWlsZF9udW1iZXIiOjI1MDgzNiwiY2xpZW10X2V2ZW50X3NvdXJjZSI6bnVsbH0='
        }

    def get_cookies(self):
        cookies = {}
        try:
            response = self.client.get('https://discord.com')
            for cookie in response.cookies:
                if cookie.name.startswith('__') and cookie.name.endswith('uid'):
                    cookies[cookie.name] = cookie.value
            return cookies
        except Exception as e:
            print(f'Failed to obtain cookies ({e})')
            return cookies

    async def accept_invite(self, token: str, invite: str, proxy_: str, status_message):
        try:
            payload = {
                'session_id': ''.join(random.choice(string.ascii_lowercase) + random.choice(string.digits) for _ in range(16))
            }

            proxy = {
                "http": f"http://{proxy_}",
                "https": f"https://{proxy_}"
            } if proxy_ else None

            response = self.client.post(
                url=f'https://discord.com/api/v10/invites/{invite}',
                headers=self.headers(token=token),
                json=payload,
                cookies=self.get_cookies(),
                proxy=proxy
            )
            
            response_json = response.json()
            status_text = ""

            if response.status_code == 200:
                self.joined_count += 1
                status_text = f"Token {token[:5]}... joined successfully"
            else:
                self.not_joined_count += 1
                status_text = f"Token {token[:5]}... failed to join ({response.status_code})"

            await status_message.edit(content=f"```\nJoining progress:\nSuccessful: {self.joined_count}\nFailed: {self.not_joined_count}\nLast action: {status_text}```")

        except Exception as e:
            self.not_joined_count += 1
            await status_message.edit(content=f"```\nError with token {token[:5]}...: {str(e)}```")

        if self.joined_count + self.not_joined_count >= len(self.tokens):
            self.done_event.set()

    def load_tokens(self):
        with open("token.txt", "r") as file:
            return [line.strip() for line in file if line.strip()]

    def load_proxies(self):
        try:
            with open("proxies.txt", "r") as file:
                return [line.strip() for line in file if line.strip()]
        except:
            return []

joiner = TokenJoiner()
rpc_task = None
rpc_all_tasks = {}
session = None
running = False
reacting = False
reacting_alt = False
reacting_task = None
autoreplies = [
    "your my weakest jr btw",
    "idk at all",
    "fat nosed loser",
    "ILL CUT YOUR HEAD OFF AND HANG IT AS MY TROPHY LMFAO",
    "YO PEDO IM RIGHT HERE",
    "COME GET YOUR HEAD CHOPPED OFF",
    "ill hoe you forever",
    "your my bitch and sadly i wont stop for that LOOOL",
    "yo i cucked your mom and you got excited",
    "i killed your dad and you got happy",
    "i raped your sister and you got excited"
]

GUILD_IDS = [
    "1369713544546877484",  # cross
    "972260152222814288",
    "1390759319838134433",
    "1258387834415349790"
]

with open("config.json", "r") as f:
    settings = json.load(f)

TOKEN = settings["token"]

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:137.0) Gecko/20100101 Firefox/137.0',
    'Accept': '*/*',
    'Content-Type': 'application/json',
    'Authorization': TOKEN,
    'Origin': 'https://discord.com',
    'Referer': 'https://discord.com/channels/@me'
}


async def rotate_tags():
    global running
    while running:
        for guild_id in GUILD_IDS:
            if not running:
                break

            data = {
                "identity_guild_id": guild_id,
                "identity_enabled": True
            }

            r = requests.put(
                "https://discord.com/api/v9/users/@me/clan",
                headers=HEADERS,
                json=data
            )

            if 200 <= r.status_code < 300:
                print(f"[+] Set guild tag to {guild_id}")
            else:
                print(f"[x] Failed for {guild_id} - {r.status_code}")
                print(r.text)

            await asyncio.sleep(4)


async def react_with_token(token, channel_id, message_id, emoji):
    emoji_encoded = urllib.parse.quote(emoji)  # <-- this line is important
    url = f"https://discord.com/api/v9/channels/{channel_id}/messages/{message_id}/reactions/{emoji_encoded}/@me"
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    async with aiohttp.ClientSession() as session:
        await session.put(url, headers=headers)

insults = [
    "SHUT THE FUCKUP", "UR A BITCH", "LOL", "SHUT YO LAME ASS UP NIGGA",
    "DONT FOLD", "DORK ASS CUNT", "FUCK ASS BITCH",
    "SMD HEADASS NIGGA LMFAO UR WORTH NOTHING TO ME", "UR MY BITCH",
    "FUCK ASS NIGGA", "?", "UR MY SEED", "UR A HOE", "NIGGA U DIED TO ME",
    "IM FASTER THEN U SON", "UR A NERD", "🤓", "DONT STEP TO ME AGAIN",
    "NIGGA FOLDED TO ME", "PIPE THE FUCK DOWN", "I OWN U SON", "UR SLOW",
    "UR A BITCH", "LMFAO", "I DONT KNOW U", "FUCK ASS CUNT", "NIGGA TRIED STEPPING",
    "HOW DID U GET HOED LIKE THAT", "DUMB ASS BITCH", "I DONT FOLD",
    "SHUT THE FUCK UP", "TRY STEPPING AGAIN", "UR A BITCH",
    "DUMB ASS NIGGA", "DUMB ASS BITCH THOUGHT HE COULD STEP",
    "DO SUM LMFAO I RULE U", "SIGN UR LIFE AWAY TO XOM", "EW WHOS THIS UGLY RANDOM ON MY REPLYS?",
    "WHY RU DUCKING?", "COME PACK ME UR SLOW", "USING 1 TOK AND STILL FUCKING THIS DORK LMFAOOOOOOOOOOOOOOOOOOOOOOOOOO",
    "THIS POORON CANT DO SHIT", "SHOW ME UR FUNDS", "LOLLL THIS DORK  CANT DO SHIT TO ME",
    "MY EGO BIGGER THAN YO DICK NIGGA", "LMAO ARENT U A PEDO?", "SHOW ME UR HARDRIVE PEDOO", "WHY ARE YOU SO SLOW LMFAOOO",
    "IM CRYING THIS KID IS GETTING RATE LIMTED", "LMFAO DONT SPEAK TO ME U EDATE SON", "LMFAO ILL TRAP U SON",
    "WHY RU FOLDING TO ME LOL", "U CANT CODE U STAND NO CHANCE AGAINST ME CRY", "LMFAO NICE DUCK KID",
    "CARVE MY NAME INTO UR SKIN CMD OWNS ME", "LOL NICE SKID", "BOW DOWN TO ME WHORE", "I OWN U CUCK",
    "BOW DOWN TO ME", "STOP PACKING", "U LOVE SUCKING ON MY DICK", "UGLY FAN", "DONT STEP I OWN THIS",
    "IM UR GOD", "U USE GRABIFY TO DOX LMFAO", "CUT 4 ME SLUT", "UR SLOW", "U CANT DO NOTHING",
    "I OWN U WHORE CMD29", "HANG URSELF JEW", "I DONT FOLD UR MY HOE", "UR PC IS SLOW",
    "NIGGAS DUCKING LMFAO", "L FUCKING PRESS CUTWHORE", "DORKS I OWN THIS CHAT", "WHY IS THIS NIGGA CRYING LOL",
    "U CANT HARM ME",  "STREAM UR DEATH", "ILL RAIL UR BITCH",
    "UR E GIRL CALLS ME DADDY LMFAO UR WORTHLESS", "OH MY GOOD LOOKING WHORE", "KEEP TYPING SO I CAN EXILE U",
    "WHY ARE YOU SO SLOW IM USING 1 ACC LOL", "BITCHLESS NIGGA HAD TO GET HIS E FRIENDS", "UR SAD AND WORTHLESS",
    "U AMOUNT TO NOTHING", "I RULE YOU", "I HOE U", "YOUR LIFE IS WORTHLESS UR PACKS ARE SLOW LOG OUT",
    "THIS NEVER STOPS", "gayest shit i seen all year", "THIS KID IS OWNED", "WHY CANT U FIGHT BACK",
    "CMD29 OWNS YOU CUCK", "FUCK ASS DORK U CANT DO SHIT", "WHO THIS BITCH THINK HE IS", "WHY ARE YOU DUCKING?",
    "COME CRY TO DADDY", "NIGGAS CANT DO SHIT", "ACCEPT UR FATE", "I KILLED U", "NICE RUN",
    "KID CANT DO SHIT HES CRYING",  "IMA BEAM U", "STOP REPPING UR SHITTY CLAN",
    "WHY ARE YOU SO UNKNOWN", "COME DO SOMETHING", "OD ON PAINKILLERS",
    "WHY ARE U SO SHITTY", "UR POOR AND CANT DO SHIT", "COME DO SOMETHING", "I RUN THIS SHIT",
    "YOU'RE A FAILURE", "STAY SILENT, I OWN YOU", "DON'T PACK ME AGAIN", 
    "YOU'RE DONE", "KEEP TALKING JR", "MY MOM TYPES FASTER THAN THIS WHAT THE FUCK LMFAOO", 
    "YO FATASS CANT TYPE", "UR MY HOE", 
    "YOU'RE THE SLUT OF THIS SERVER", "YOU'RE PATHETIC", 
    "YOU'LL NEVER BE GOOD ENOUGH", "KEEP CRYING", "I'LL TAKE EVERYTHING FROM YOU",
    "YOU'RE EMBARRASSING YOURSELF", "YOUR BEST IS STILL TRASH", "BOW DOWN AND ACCEPT DEFEAT",
    "YOU'RE A NOBODY",  "SIT DOWN AND SHUT UP",
    "EVERYONE'S TIRED OF YOUR BS", "I'M YOUR GOD CUCK", "YOU ALR LOST LMFAOP",
    "NOTHING YOU DO WILL WORK", "KEEP HIDING BEHIND YOUR SCREEN", "YOUR LIFE'S A JOKE",
    "I'M UR OWNER, YOU'RE ASS", "SAY SOMETHING",
    "COME CHALLENGE ME", "YOUR WHOLE EXISTENCE IS TO SERVE ME","HOW ARE YOU USING A SKIDDED CLIENT AND STILL SLOW WTF 😂 "
]


bane = [
    "SHUT THE FUCKUP", "UR A BITCH", "LOL", "SHUT YO LAME ASS UP NIGGA",
    "DONT FOLD", "DORK ASS CUNT", "FUCK ASS BITCH",
    "SMD HEADASS NIGGA LMFAO UR WORTH NOTHING TO ME", "UR MY BITCH",
    "FUCK ASS NIGGA", "?", "UR MY SEED", "UR A HOE", "NIGGA U DIED TO ME",
    "IM FASTER THEN U SON", "UR A NERD", "🤓", "DONT STEP TO ME AGAIN",
    "NIGGA FOLDED TO ME", "PIPE THE FUCK DOWN", "I OWN U SON", "UR SLOW",
    "UR A BITCH", "LMFAO", "I DONT KNOW U", "FUCK ASS CUNT", "NIGGA TRIED STEPPING",
    "HOW DID U GET HOED LIKE THAT", "DUMB ASS BITCH", "I DONT FOLD",
    "SHUT THE FUCK UP", "TRY STEPPING AGAIN", "UR A BITCH",
    "DUMB ASS NIGGA", "DUMB ASS BITCH THOUGHT HE COULD STEP",
    "DO SUM LMFAO I RULE U", "SIGN UR LIFE AWAY TO J4J", "I DONT FOLD ILL GO FOREVER",
    "WHY RU DUCKING?", "UR NOT FAST COME AUTO AND STILL DIE", "ONE CLIENT CAN STILL CUCK U",
    "THIS POORON CANT DO SHIT", "1 2 3 4 5 6 7 8 9 10 LMFAO U FUCKING DIED", "SHOW ME UR FUNDS", "LOLLL THIS DORK  CANT DO SHIT TO ME",
    "MY EGO BIGGER THAN YO DICK NIGGA", "LMAO ARENT U A PEDO?", "SHOW ME UR HARDRIVE PEDOO", "WHY ARE YOU SO FAT LOOL",
    "KID IS GETTING RATE LIMTED", "LMFAO DONT SPEAK TO ME U EDATE SON", "LMFAO ILL TRAP U SON",
    "WHY RU FOLDING TO ME LOL", " U STAND NO CHANCE AGAINST ME CRY", "LMFAO NICE DUCK KID", 
    "CARVE MY NAME INTO UR SKIN", "LOL NICE FOLD", "BOW DOWN TO ME WHORE", "I OWN U CUCK", 
    "BOW DOWN TO ME", "STOP PACKING", "U LOVE SUCKING ON MY DICK", "UGLY FAN", "DONT STEP I OWN THIS",
    "IM UR GOD", "U USE GRABIFY TO DOX LMFAO", "CUT 4 ME SLUT", "UR SLOW", "U CANT DO NOTHING",
    "I OWN U WHORE", "HANG URSELF JEW", "I DONT FOLD UR MY HOE", "I NEVER FOLD OR DIE ILL MAKE YOU BLEED I RUN YOU",
    "NIGGAS DUCKING LMFAO", "L FUCKING PRESS ", "DORK ASS NIGGA", "WHY IS THIS NIGGA CRYING LOL",
    "U CANT HARM ME", "YOUS A BITCH LOL KILL URSELF", "STREAM UR DEATH", "ILL RAIL UR BITCH",
    "UR E GIRL DONT FW U ", "U FINGER URSELF", "KEEP TYPING SO I CAN EXILE U", 
    "WHY ARE YOU SO SLOW IM USING 1 ACC LOL", "BITCHLESS NIGGA HAD TO GET HIS E FRIENDS", "UR SAD AND WORTHLESS",
    "U AMOUNT TO NOTHING", "I RULE YOU", "I HOE U", "YOUR LIFE IS WORTHLESS UR PACKS ARE SLOW LOG OUT",
    "THIS NEVER STOPS", "gayest shit i seen all year", "THIS KID IS OWNED", "WHY CANT U FIGHT BACK",
    "J4J OWNS YOU CUCK", "FUCK ASS DORK U CANT DO SHIT", "WHO THIS BITCH THINK HE IS", "WHY ARE YOU DUCKING?",
    "COME CRY TO DADDY", "NIGGA CANT DO SHIT", "ACCEPT UR FATE", "I KILLED U", "NICE RUN", 
    "KID CANT DO SHIT HES CRYING", "I OWN ALL UR E GIRLS", "IMA BEAM U", "STOP REPPING UR SHITTY CLAN",
    "2779 WAS MORE HARMFUL THAN THIS", "WHY ARE YOU SO UNKNOWN", "COME DO SOMETHING", "OD ON PAINKILLERS",
    "WHY ARE U SO SHITTY", "UR POOR HTML CANT DO SHIT", "COME DO SOMETHING", "I RUN THIS SHIT",
    "YOU'RE A FAILURE", "STAY SILENT, I OWN YOU", "DON'T PACK ME AGAIN", 
    "I HOE YOU UR SHITTY CORD CANT OUTLAST ME I DONT DIE", "KEEP TALKING JR", "MY MOM TYPES FASTER THAN THIS WHAT THE FUCK LMFAOO", 
    "YO FATASS CANT TYPE", "UR MY HOE", "KEEP CRYING", "I'LL TAKE EVERYTHING FROM YOU",
    "YOU'RE EMBARRASSING YOURSELF", "YOUR FUCKING ASS", "BOW DOWN AND ACCEPT DEFEAT",
    "YOU'RE A NOBODY",  "SIT DOWN AND SHUT UP",
    "EVERYONE'S TIRED OF YOUR BS", "I'M YOUR GOD CUCK", "YOU ALR LOST LMFAOP",
    "NOTHING YOU DO WILL WORK", "KEEP HIDING BEHIND YOUR SCREEN", "YOUR LIFE'S A JOKE",
    "I'M UR OWNER, YOU'RE ASS", "SAY SOMETHING",
    "COME CHALLENGE ME", "YOUR WHOLE EXISTENCE IS TO SERVE ME","HOW ARE YOU USING A SKIDDED CLIENT AND STILL SLOW WTF 😂 "
    "SHUT THE FUCKUP", "UR A BITCH", "LOL", "SHUT YO LAME ASS UP NIGGA",
    "DONT FOLD", "DORK ASS CUNT", "FUCK ASS BITCH",
    "SMD HEADASS NIGGA LMFAO UR WORTH NOTHING TO ME", "UR MY BITCH",
    "FUCK ASS NIGGA", "?", "UR MY SEED", "UR A HOE", "NIGGA U DIED TO ME",
    "IM FASTER THEN U SON", "UR A NERD", "🤓", "DONT STEP TO ME AGAIN",
    "NIGGA FOLDED TO ME", "PIPE THE FUCK DOWN", "I OWN U SON", "UR SLOW",
    "UR A BITCH", "LMFAO", "I DONT KNOW U", "FUCK ASS CUNT", "NIGGA TRIED STEPPING",
    "HOW DID U GET HOED LIKE THAT", "DUMB ASS BITCH", "I DONT FOLD",
    "SHUT THE FUCK UP", "TRY STEPPING AGAIN", "UR A BITCH",
    "DUMB ASS NIGGA", "DUMB ASS BITCH THOUGHT HE COULD STEP",
    "OUT LAST ME I NEVER DIE", "COME DIE TO ME NIGGA", 
]

autopin_targets = {}  # Dict: {channel_id: user_id}
autopin_enabled = set()

ss_folder = "ss"
os.makedirs(ss_folder, exist_ok=True)
start_time = datetime.datetime.utcnow()

trap_flags = {}       # Maps author_id to a boolean flag
trap_tasks = {}       # Maps author_id to the asyncio task

conversation_flow = [
    ("Hey, what’s up?", "Not much, just contemplating the meaning of life... and snacks."),
    ("You ever think about how weird humans are?", "All the time! Like, why do we put round pizzas in square boxes?"),
    ("I just finished binge-watching a series.", "Which one? Let me guess, it’s about people making bad decisions?"),
    ("I tried cooking the other day.", "How’d that go? Did you end up with a Michelin star or just a smoke alarm?"),
    ("I really need to exercise.", "Same. My couch is starting to feel like my best friend."),
    ("What’s your favorite pizza topping?", "Pineapple. It’s the ultimate rebel topping!"),
    ("Do you believe in aliens?", "Of course! They probably look at us and think, ‘What are they doing?’"),
    ("Why do people always say ‘break a leg’?", "Because that’s how you get a standing ovation!"),
    ("I want to travel the world.", "Me too! But I also want to travel from my bed to the couch."),
    ("Why do we park in driveways and drive on parkways?", "Honestly, that’s the biggest mystery of our time."),
    ("I wish I could teleport.", "Right? Imagine skipping traffic and just appearing at the beach."),
    ("Ever notice how cats act like they own the place?", "Definitely! They’re like furry little dictators."),
    ("Why do we call it ‘rush hour’ when nothing moves?", "It’s basically a time for collective frustration."),
    ("I really need to stop procrastinating.", "Same. I’ve been meaning to do that since 2019."),
    ("What would you do with a million dollars?", "Probably buy a lifetime supply of tacos and regret nothing."),
    ("You got any hidden talents?", "I can eat an entire pizza by myself. Does that count?"),
    ("What’s your spirit animal?", "Definitely a sloth. I live life in the slow lane."),
    ("I love naps.", "Naps are like time travel, but with more drool."),
    ("What’s your favorite childhood memory?", "Sneaking cookies when my parents weren’t looking!"),
    ("Why do we even bother with alarm clocks?", "They’re just tiny robots whose sole purpose is to ruin our dreams."),
    ("I heard laughter is the best medicine.", "That explains why my doctor is a stand-up comedian."),
    ("What’s your go-to karaoke song?", "Anything that lets me scream my feelings out!"),
    ("You think social media is real?", "Of course! Just like unicorns and that guy who claims he can cook."),
    ("What’s your dream job?", "Professional ice cream taster. Who wouldn’t want that?"),
    ("I can’t believe it’s already November.", "I know, right? Time flies when you’re having fun—or when you’re lost on the internet."),
    ("Do you remember when we thought 2020 was going to be the best year ever?", "Yeah, I think we all need a refund for that one."),
    ("What’s your favorite way to waste time?", "Scrolling through memes. It’s basically an art form."),
    ("Why is it so hard to get out of bed?", "Because it’s the ultimate trap of comfort and denial."),
    ("What do you think about online dating?", "It’s like shopping for relationships. Returns not accepted."),
    ("What’s your favorite meme?", "Anything with dogs. They’re just so relatable!"),
    ("Why do I feel like adulting is a scam?", "Because it totally is! Where’s my magical money tree?"),
    ("You ever notice how coffee is just a hug in a mug?", "Absolutely! And without it, I’m basically a zombie."),
    ("What’s the most ridiculous thing you’ve ever done?", "Probably trying to be an adult. What was I thinking?"),
    ("You ever talk to yourself?", "Only when I need expert advice. Turns out I’m not very reliable."),
    ("Why do I feel like everyone on Instagram is a liar?", "Because they are! That’s not a ‘no filter’ face; that’s Photoshop."),
    ("What’s your guilty pleasure?", "Eating an entire pint of ice cream while crying. It’s therapeutic."),
    ("Do you think I could survive in the wild?", "Only if there are drive-thrus and Wi-Fi."),
    ("Why do we have to adult?", "Can’t we just be kids with credit cards?"),
    ("What’s your ideal way to die?", "Laughing while eating pizza. I want my last meal to be glorious."),
    ("Do you ever feel like life is just a video game?", "Totally! I’m just waiting for the cheat codes."),
    ("You think I could get famous on TikTok?", "Only if your life is a continuous fail compilation."),
    ("What’s the weirdest thing you’ve ever eaten?", "That questionable sushi from a gas station. Never again."),
    ("If you could be any fictional character, who would you be?", "Probably the one with the least responsibilities. Hello, Patrick Star!"),
    ("Do you think pets judge us?", "Of course! They’re just better at hiding their judgment."),
    ("What’s your spirit vegetable?", "Definitely a potato. I’m just as versatile, but way less attractive."),
    ("Why do we call it a ‘building’ if it’s already built?", "That’s deep, man. Mind blown."),
    ("Do you ever think about how little we know?", "All the time. Ignorance is bliss, right?"),
    ("Why do people always say ‘YOLO’?", "Because they need a reason to justify their bad decisions."),
    ("What’s your biggest fear?", "Getting caught in a never-ending scroll of TikTok."),
    ("Do you believe in ghosts?", "Of course! They’re just hanging out, judging our life choices."),
    ("What’s the best way to start a Monday?", "With a strong coffee and a weak excuse to call in sick."),
    ("Why do I feel like I’m always late?", "Because time is just a social construct, and I refuse to participate."),
    ("Do you think we’ll ever have flying cars?", "Only if the world is ready for that level of chaos."),
    ("Why do people always say ‘live, laugh, love’?", "Because they need something to put on their wall decor."),
    ("What’s your idea of a perfect weekend?", "Not leaving my house and binge-watching until I forget who I am."),
    ("What’s your go-to excuse for skipping plans?", "I have to wash my hair. Every. Single. Time."),
    ("Do you think aliens are out there?", "Definitely! They’re probably watching us and laughing."),
    ("What’s the most embarrassing thing you’ve done?", "Tried to impress someone and tripped over air. Classic."),
    ("If you could time travel, where would you go?", "Back to when my metabolism was faster."),
    ("Why do they call it ‘fast food’?", "Because waiting in line for 20 minutes feels like eternity."),
    ("What’s your favorite type of humor?", "Sarcasm. It’s the only thing keeping me sane."),
    ("Do you think we’ll ever have robot overlords?", "Only if they promise to keep the Wi-Fi running."),
    ("What’s your favorite conspiracy theory?", "That birds aren’t real. They’re just government drones."),
    ("Ever get that feeling you’re being watched?", "Only when I forget to close the curtains. Thanks, nosy neighbors."),
    ("Why do we always forget where we put our keys?", "Because they’re conspiring against us, obviously."),
    ("What’s the worst haircut you ever had?", "The one that made me look like a confused mushroom."),
    ("Do you think social media is ruining relationships?", "Only if you count comparing your love life to everyone else’s highlight reel."),
    ("What’s your biggest regret?", "Not taking that chance to eat dessert for breakfast."),
    ("Why do we call it ‘adulting’?", "Because ‘faking it till you make it’ sounded too easy."),
    ("What’s your favorite drink?", "Anything with caffeine and a dash of desperation."),
    ("Do you believe in love at first sight?", "Nah, that’s just a trick of the light. It’s called lust."),
    ("Ever had a crush on a fictional character?", "Isn’t that basically a rite of passage?"),
    ("Why do people make fun of dad jokes?", "Because they’re secretly hilarious and we all know it."),
    ("What’s your worst habit?", "Probably not taking my own advice. Who would listen to me anyway?"),
    ("What’s your favorite ice cream flavor?", "Anything with chocolate. I’m basically a chocoholic."),
    ("Why do we even have rules?", "To make breaking them feel more exciting, obviously."),
    ("Do you think we could live without phones?", "Only if we were ready to revert to cave-dwelling."),
    ("What’s your favorite way to chill?", "Ignoring responsibilities while snuggled up with snacks."),
    ("Why is it so hard to find good memes?", "Because the internet is vast, and I’m just one person."),
    ("If you could live anywhere, where would it be?", "Somewhere with endless pizza and no responsibilities."),
    ("Why does adulting feel like a scam?", "Because no one told me I’d have to pay bills for being alive."),
    ("What’s your ultimate comfort food?", "Anything deep-fried. Because health is overrated."),
    ("Do you think we’ll ever find out what cats are thinking?", "Probably not. They’re secretive little ninjas."),
    ("What’s the most random thing you’ve ever Googled?", "‘How to train a cat to do backflips’. It was a dark time."),
    ("Do you believe in karma?", "Definitely! That’s why I’m always nice to pizza delivery people."),
    ("What’s your guilty pleasure song?", "Anything by Justin Bieber. Don’t judge me."),
    ("Why do we call it ‘the great outdoors’?", "Because ‘the place where mosquitoes feast on your blood’ sounds less appealing."),
    ("What’s your idea of a perfect party?", "One where everyone brings snacks and no one judges my dance moves."),
    ("Do you think we’ll ever have a world without hate?", "Only if we can make ‘free pizza for all’ a law."),
    ("What’s the weirdest dream you’ve ever had?", "Something about flying llamas and ice cream. I still don’t understand it."),
    ("Why do we even need sleep?", "To dream of all the pizza we wish we could eat."),
    ("If you could invent something, what would it be?", "A device that makes snacks appear with a button press."),
    ("What’s your favorite quote?", "‘Just keep swimming.’ – Dory. It’s motivational and fishy."),
    ("Do you think people ever change?", "Only if they run out of snacks. Then they become desperate."),
    ("What’s your biggest pet peeve?", "People who chew loudly. It’s a crime against humanity."),
    ("Why do we always forget passwords?", "Because the universe wants us to suffer in silence."),
    ("What’s your favorite movie genre?", "Anything with explosions and questionable plot lines."),
    ("Do you believe in fate?", "Only when it leads to free food. Then it’s definitely destiny."),
    ("What’s your ideal vacation?", "Somewhere with sun, sand, and no responsibilities."),
    ("Do you think we’ll ever colonize Mars?", "Only if they have Wi-Fi and good pizza delivery."),
    ("What’s the most absurd thing you’ve ever heard?", "Someone said they don’t like pizza. How is that even possible?"),
    ("Why do we even have rules for grammar?", "To make writing more complicated than it needs to be."),
    ("What’s your go-to excuse for being late?", "‘Traffic was terrible!’ works every time, trust me."),
    ("If you could have any superpower, what would it be?", "The power to eat pizza without gaining weight."),
    ("Why do we need friends?", "To validate our terrible decisions and share snacks."),
    ("What’s the funniest thing you’ve ever seen?", "A cat trying to catch its tail. Pure comedy gold."),
    ("Do you think we’ll ever figure out what life is all about?", "Probably not. We’re all just winging it."),
    ("What’s your worst habit?", "Procrastinating until the last minute. It’s an art form."),
    ("What’s your favorite way to celebrate?", "Eating cake. It’s the only acceptable excuse for gluttony."),
    ("Why do we need breaks?", "To recharge and pretend we’re working hard."),
    ("What’s the most ridiculous trend you’ve seen?", "That one where people wore socks with sandals. Like, why?"),
    ("Do you think we’ll ever find a cure for boredom?", "Probably not. We’re destined to be bored forever."),
    ("What’s your ultimate dream?", "To live in a world where calories don’t count."),
    ("Why do people say ‘money can’t buy happiness’?", "Because they’ve never had an unlimited pizza budget."),
    ("What’s your secret talent?", "I can eat an entire pizza by myself. I’m basically a champion."),
    ("Do you think we’ll ever have peace on Earth?", "Only if we make pizza the universal currency."),
    ("What’s your favorite way to relax?", "Binge-watching anything that distracts me from life."),
    ("Why do we even have weekends?", "To recuperate from the chaos of weekdays. It’s a cruel cycle."),
    ("What’s your biggest dream?", "To have a never-ending supply of pizza and Netflix."),
    ("Do you think we’ll ever understand women?", "Only if we start taking notes. Seriously."),
    ("What’s your favorite type of weather?", "Anything that lets me stay indoors without guilt."),
    ("Why do we even have chores?", "To remind us that adulthood is a scam."),
    ("What’s your favorite thing to do when you’re bored?", "Start a deep dive into the rabbit hole of YouTube."),
    ("Do you think aliens would find us fascinating?", "Probably! They’d be like, ‘What are they doing with their lives?’"),
    ("What’s the most absurd thing you’ve ever done?", "Attempted to cook while following a Pinterest recipe. Spoiler: It was a disaster."),
    ("Why do people complain about Mondays?", "Because they just want to sleep in and ignore responsibilities."),
    ("What’s your biggest pet peeve?", "When people don’t return my Tupperware. It’s like they’ve stolen a piece of my soul."),
    ("What’s your idea of a perfect day?", "Waking up to pizza and realizing it’s a holiday."),
    ("Do you believe in ghosts?", "Definitely! They’re just hanging around, judging our life choices."),
    ("What’s your go-to drink?", "Anything that’s caffeinated and potentially life-saving."),
    ("What’s your favorite conspiracy theory?", "That the government is secretly run by cats. It explains everything."),
    ("Why do we even need rules?", "To make breaking them feel like an exciting adventure."),
    ("What’s your secret to happiness?", "Pizza. Lots and lots of pizza."),
    ("Do you think we’ll ever discover the meaning of life?", "Probably not. We’re just here for the pizza."),
    ("What’s your favorite thing about being an adult?", "Nothing. I prefer the simplicity of childhood."),
    ("Why do we have to deal with adult problems?", "Because we made bad life choices in our youth."),
    ("What’s your ultimate goal in life?", "To be able to eat pizza guilt-free every day."),
    ("Do you think life is unfair?", "Absolutely! Pizza should be a basic human right."),
    ("What’s the weirdest thing you’ve ever eaten?", "That questionable mystery meat at school lunch. Never again."),
    ("Why do we even bother with social norms?", "To make life more complicated than it needs to be."),
    ("What’s your favorite way to unwind?", "Eating snacks while scrolling through my phone."),
    ("Do you think we’ll ever live in harmony?", "Only if pizza is involved in the peace treaty."),
    ("What’s your favorite way to spend a rainy day?", "Cuddled up with pizza and a good movie."),
    ("Why do we need dreams?", "To escape the harsh reality of our lives, even if just for a moment."),
    ("What’s your biggest insecurity?", "That I’ll never find pizza that’s good enough."),
    ("Do you think we’ll ever figure out the meaning of love?", "Only if it’s pizza-related. Then we might have a chance."),
    ("What’s your go-to karaoke song?", "Anything that lets me belt out my feelings."),
    ("Why do we call it ‘fast food’?", "Because waiting in line for an hour feels like a lifetime."),
    ("What’s the most embarrassing thing you’ve done in public?", "Tripped over nothing and looked like a fool. Classic."),
    ("Do you think we’ll ever have a world without stress?", "Only if we live on a tropical island with unlimited pizza."),
    ("What’s your secret for a happy life?", "Always have snacks on hand and never forget the pizza."),
    ("Why do we even bother trying?", "Because we have to keep pretending we know what we’re doing."),
    ("What’s your biggest dream?", "To find a magical place where pizza never runs out."),
    ("Do you think we’ll ever have robots that do everything for us?", "Only if they come equipped with a pizza function."),
    ("What’s your ultimate fantasy?", "Living in a world where calories don’t exist."),
    ("Why do we even need friends?", "To share snacks and validate our questionable life choices."),
    ("What’s your favorite way to be lazy?", "Binge-watching shows while lying on the couch."),
    ("Do you think we’ll ever achieve world peace?", "Only if pizza becomes the universal currency."),
    ("What’s your biggest fear?", "Running out of snacks during a Netflix marathon."),
    ("Why do we have to deal with adult problems?", "Because we didn’t take our childhood seriously."),
    ("What’s your favorite childhood memory?", "Sneaking cookies when no one was looking."),
    ("Do you think we’ll ever find a cure for boredom?", "Only if it involves unlimited pizza and Netflix."),
    ("What’s the funniest thing you’ve ever seen?", "A cat trying to catch its tail. Instant comedy gold."),
    ("Why do we call it ‘fast food’?", "Because waiting 20 minutes for a burger feels like forever."),
    ("What’s your ultimate dream job?", "Professional pizza taster. It’s basically my calling."),
    ("Do you think we’ll ever understand women?", "Only if we start taking notes and paying attention."),
    ("What’s your idea of a perfect party?", "One where everyone brings pizza and we laugh until we cry."),
    ("Why do we even bother with relationships?", "To have someone to blame for our bad life choices."),
    ("What’s your favorite ice cream flavor?", "Anything that’s cold, creamy, and full of chocolate."),
    ("Do you believe in love at first sight?", "Only if pizza is involved. Then it’s definitely true."),
    ("What’s your favorite way to express yourself?", "Through pizza-themed memes and questionable dance moves."),
    ("Why do we even have to work?", "To afford our pizza addiction, of course."),
    ("What’s the most absurd thing you’ve ever heard?", "Someone said they don’t like pizza. Unbelievable!"),
    ("Why do we even bother trying to understand life?", "Because pizza makes everything better, even confusion."),
    ("What’s your secret to happiness?", "Pizza. Lots and lots of pizza."),
    ("Do you think we’ll ever understand why we exist?", "Only if it involves pizza. Then we might have a shot."),
    ("What’s your favorite way to spend a Saturday?", "Cuddled up with pizza and a movie marathon."),
    ("Do you think aliens exist?", "Definitely! They’re probably watching us eat pizza."),
    ("What’s your idea of a perfect vacation?", "Sitting on a beach with pizza and no responsibilities."),
    ("Do you think we’ll ever figure out the meaning of happiness?", "Only if it leads to pizza. Then we might be on to something."),
    ("What’s your biggest regret?", "Not eating enough pizza in my life."),
    ("What’s your ultimate goal?", "To become a pizza connoisseur and travel the world eating pizza."),
    ("Do you think we’ll ever understand what it means to be human?", "Only if pizza is part of the definition."),
    ("What’s your favorite childhood TV show?", "Anything that had snacks as a central theme."),
    ("Why do we even have to face our fears?", "To eat pizza afterward as a reward."),
    ("What’s your secret talent?", "I can eat an entire pizza in one sitting. It’s a gift."),
    ("Do you think we’ll ever find out what makes us happy?", "Only if it involves pizza. Then we’ll have a clue."),
    ("What’s your favorite way to cope with stress?", "Pizza. Always pizza."),
    ("What’s your ultimate fantasy?", "Living in a world where pizza is the only food group."),
    ("Why do we even need to learn?", "To know how to make the perfect pizza, obviously."),
    ("What’s your favorite thing about your job?", "Eating pizza during lunch breaks."),
    ("Do you think we’ll ever achieve total world peace?", "Only if pizza is the solution."),
    ("What’s your biggest struggle?", "Choosing between too many pizza toppings."),
    ("What’s your favorite guilty pleasure?", "Binge-watching cheesy reality TV while eating pizza."),
    ("Why do we even have to deal with disappointment?", "So we can appreciate pizza even more."),
    ("What’s your ultimate dream?", "To open a pizza shop that never closes."),
    ("Do you believe in love?", "Only if it involves pizza. Then it’s real."),
    ("What’s your idea of a perfect night out?", "Dinner at a pizza place followed by a movie marathon."),
    ("What’s your secret to staying motivated?", "Pizza. Always pizza."),
    ("Why do we even have to deal with heartbreak?", "To remind us that pizza will always be there for us."),
    ("What’s your favorite thing about fall?", "Pumpkin spice lattes and the promise of pizza season."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it’s pizza-related."),
    ("What’s your biggest challenge?", "Resisting the urge to eat pizza at all times."),
    ("What’s your favorite thing to do with friends?", "Pizza parties and movie marathons."),
    ("Why do we even have to deal with loss?", "So we can appreciate pizza even more."),
    ("What’s your ultimate goal in life?", "To eat pizza in every country."),
    ("Do you think we’ll ever find the meaning of love?", "Only if it’s pizza-related. Then we might have a shot."),
    ("What’s your idea of a perfect date?", "Pizza and a cozy movie night."),
    ("Why do we even bother trying?", "Because pizza makes it worth it."),
    ("What’s your biggest wish?", "To have pizza as the only food option."),
    ("Do you think we’ll ever live in harmony?", "Only if pizza is involved in the peace treaty."),
    ("What’s your favorite thing about winter?", "Hot chocolate and pizza by the fire."),
    ("What’s your biggest regret in life?", "Not eating more pizza when I had the chance."),
    ("What’s your ultimate dream job?", "Pizza taster, obviously."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it involves pizza."),
    ("What’s your idea of a perfect Saturday?", "Cuddled up with pizza and my favorite show."),
    ("What’s your biggest fear?", "Running out of pizza during a movie marathon."),
    ("Why do we even have to deal with disappointment?", "So we can appreciate pizza even more."),
    ("What’s your favorite thing about being single?", "Unlimited pizza and no sharing."),
    ("Do you think we’ll ever find the meaning of life?", "Only if it involves pizza."),
    ("What’s your idea of a perfect family gathering?", "Pizza and laughter until we cry."),
    ("Why do we even have to deal with stress?", "To remind us that pizza is the answer."),
    ("What’s your favorite way to celebrate an achievement?", "Pizza party, obviously."),
    ("What’s your biggest pet peeve about social media?", "When people post photos of their food, but it’s not pizza."),
    ("Do you think we’ll ever figure out what makes us happy?", "Only if it’s pizza-related."),
    ("What’s your ultimate dream vacation?", "Eating pizza in every country."),
    ("Why do we even have to face challenges?", "So we can appreciate pizza even more."),
    ("What’s your biggest wish for the future?", "To live in a world where pizza is the only food."),
    ("What’s your idea of a perfect evening?", "Pizza and a good movie."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it involves pizza."),
    ("What’s your favorite childhood memory?", "Eating pizza with friends."),
    ("What’s your biggest struggle in life?", "Choosing between too many pizza toppings."),
    ("What’s your ultimate goal in life?", "To eat pizza in every country."),
    ("Do you think we’ll ever figure out what it means to be human?", "Only if pizza is part of the definition."),
    ("What’s your favorite way to spend a lazy day?", "Binge-watching shows with pizza."),
    ("What’s your biggest regret?", "Not eating enough pizza in my life."),
    ("Do you think we’ll ever find the secret to true happiness?", "Only if it involves pizza."),
    ("What’s your favorite way to unwind?", "Pizza and Netflix."),
    ("What’s your ultimate dream?", "To open a pizza shop that never closes."),
    ("Why do we even have to deal with adult problems?", "Because we made bad life choices."),
    ("What’s your biggest fear?", "Running out of pizza during a movie marathon."),
    ("What’s your idea of a perfect Saturday?", "Cuddled up with pizza and a movie marathon."),
    ("Do you think we’ll ever achieve total world peace?", "Only if pizza becomes the universal currency."),
    ("What’s your ultimate fantasy?", "Living in a world where pizza is the only food group."),
    ("What’s your favorite childhood TV show?", "Anything that had snacks as a central theme."),
    ("Why do we even bother with relationships?", "To have someone to blame for our bad life choices."),
    ("What’s your biggest insecurity?", "That I’ll never find pizza that’s good enough."),
    ("Do you think we’ll ever figure out what makes us happy?", "Only if it involves pizza."),
    ("What’s your go-to comfort food?", "Pizza, obviously."),
    ("What’s your idea of a perfect vacation?", "Sitting on a beach with pizza and no responsibilities."),
    ("Why do we even have to face our fears?", "To eat pizza afterward as a reward."),
    ("What’s your biggest dream?", "To find a magical place where pizza never runs out."),
    ("Do you think we’ll ever find the secret to happiness?", "Only if it’s pizza-related."),
    ("What’s your favorite way to cope with stress?", "Pizza. Always pizza."),
    ("Why do we even bother trying to understand life?", "Because pizza makes everything better, even confusion."),
    ("What’s your ultimate goal?", "To become a pizza connoisseur and travel the world eating pizza."),
    ("What’s your idea of a perfect date?", "Pizza and a cozy movie night."),
    ("Why do we even have to deal with heartbreak?", "To remind us that pizza will always be there for us."),
    ("What’s your favorite thing about fall?", "Pumpkin spice lattes and the promise of pizza season."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it’s pizza-related."),
    ("What’s your biggest challenge?", "Resisting the urge to eat pizza at all times."),
    ("What’s your favorite way to be lazy?", "Binge-watching shows while lying on the couch."),
    ("Do you think we’ll ever live in harmony?", "Only if pizza is involved in the peace treaty."),
    ("What’s your favorite way to spend a rainy day?", "Cuddled up with pizza and a good movie."),
    ("Why do we need dreams?", "To escape the harsh reality of our lives, even if just for a moment."),
    ("What’s your biggest insecurity?", "That I’ll never find pizza that’s good enough."),
    ("What’s your favorite guilty pleasure?", "Binge-watching cheesy reality TV while eating pizza."),
    ("What’s your idea of a perfect night out?", "Dinner at a pizza place followed by a movie marathon."),
    ("What’s your ultimate dream job?", "Pizza taster, obviously."),
    ("Why do we even need to learn?", "To know how to make the perfect pizza, obviously."),
    ("What’s your secret to staying motivated?", "Pizza. Always pizza."),
    ("What’s your biggest wish?", "To have pizza as the only food option."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it involves pizza."),
    ("What’s your favorite way to celebrate an achievement?", "Pizza party, obviously."),
    ("What’s your idea of a perfect family gathering?", "Pizza and laughter until we cry."),
    ("Why do we even have to deal with disappointment?", "So we can appreciate pizza even more."),
    ("What’s your ultimate dream vacation?", "Eating pizza in every country."),
    ("What’s your biggest pet peeve about social media?", "When people post photos of their food, but it’s not pizza."),
    ("What’s your ultimate goal in life?", "To eat pizza in every country."),
    ("Do you think we’ll ever find the meaning of love?", "Only if it’s pizza-related. Then we might have a shot."),
    ("What’s your biggest regret?", "Not eating more pizza when I had the chance."),
    ("What’s your favorite thing about being single?", "Unlimited pizza and no sharing."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it involves pizza."),
    ("What’s your idea of a perfect evening?", "Pizza and a good movie."),
    ("Why do we even bother trying?", "Because pizza makes it worth it."),
    ("What’s your biggest fear?", "Running out of pizza during a movie marathon."),
    ("Do you think we’ll ever find out what makes us happy?", "Only if it’s pizza-related."),
    ("What’s your favorite thing to do with friends?", "Pizza parties and movie marathons."),
    ("What’s your biggest wish for the future?", "To live in a world where pizza is the only food."),
    ("What’s your ultimate fantasy?", "Living in a world where pizza is the only food group."),
    ("What’s your idea of a perfect Saturday?", "Cuddled up with pizza and a movie marathon."),
    ("What’s your biggest struggle in life?", "Choosing between too many pizza toppings."),
    ("Do you think we’ll ever figure out what it means to be human?", "Only if pizza is part of the definition."),
    ("What’s your favorite childhood memory?", "Eating pizza with friends."),
    ("What’s your idea of a perfect date?", "Pizza and a cozy movie night."),
    ("Why do we even bother with relationships?", "To have someone to blame for our bad life choices."),
    ("What’s your biggest regret?", "Not eating more pizza when I had the chance."),
    ("What’s your ultimate goal in life?", "To eat pizza in every country."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it involves pizza."),
    ("What’s your go-to comfort food?", "Pizza, obviously."),
    ("What’s your idea of a perfect vacation?", "Sitting on a beach with pizza and no responsibilities."),
    ("Why do we even have to face our fears?", "To eat pizza afterward as a reward."),
    ("What’s your biggest dream?", "To find a magical place where pizza never runs out."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it’s pizza-related."),
    ("What’s your favorite way to cope with stress?", "Pizza. Always pizza."),
    ("Why do we even bother trying to understand life?", "Because pizza makes everything better, even confusion."),
    ("What’s your ultimate goal?", "To become a pizza connoisseur and travel the world eating pizza."),
    ("What’s your idea of a perfect date?", "Pizza and a cozy movie night."),
    ("Why do we even have to deal with heartbreak?", "To remind us that pizza will always be there for us."),
    ("What’s your favorite thing about fall?", "Pumpkin spice lattes and the promise of pizza season."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it’s pizza-related."),
    ("What’s your biggest challenge?", "Resisting the urge to eat pizza at all times."),
    ("What’s your favorite way to be lazy?", "Binge-watching shows while lying on the couch."),
    ("Do you think we’ll ever live in harmony?", "Only if pizza is involved in the peace treaty."),
    ("What’s your favorite way to spend a rainy day?", "Cuddled up with pizza and a good movie."),
    ("Why do we need dreams?", "To escape the harsh reality of our lives, even if just for a moment."),
    ("What’s your biggest insecurity?", "That I’ll never find pizza that’s good enough."),
    ("What’s your favorite guilty pleasure?", "Binge-watching cheesy reality TV while eating pizza."),
    ("What’s your idea of a perfect night out?", "Dinner at a pizza place followed by a movie marathon."),
    ("What’s your ultimate dream job?", "Pizza taster, obviously."),
    ("Why do we even need to learn?", "To know how to make the perfect pizza, obviously."),
    ("What’s your secret to staying motivated?", "Pizza. Always pizza."),
    ("What’s your biggest wish?", "To have pizza as the only food option."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it involves pizza."),
    ("What’s your favorite way to celebrate an achievement?", "Pizza party, obviously."),
    ("What’s your idea of a perfect family gathering?", "Pizza and laughter until we cry."),
    ("Why do we even have to deal with disappointment?", "So we can appreciate pizza even more."),
    ("What’s your ultimate dream vacation?", "Eating pizza in every country."),
    ("What’s your biggest pet peeve about social media?", "When people post photos of their food, but it’s not pizza."),
    ("What’s your ultimate goal in life?", "To eat pizza in every country."),
    ("Do you think we’ll ever find the meaning of love?", "Only if it’s pizza-related. Then we might have a shot."),
    ("What’s your biggest regret?", "Not eating more pizza when I had the chance."),
    ("What’s your favorite thing about being single?", "Unlimited pizza and no sharing."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it involves pizza."),
    ("What’s your idea of a perfect evening?", "Pizza and a good movie."),
    ("Why do we even bother trying?", "Because pizza makes it worth it."),
    ("What’s your biggest fear?", "Running out of pizza during a movie marathon."),
    ("Do you think we’ll ever find out what makes us happy?", "Only if it’s pizza-related."),
    ("What’s your favorite thing to do with friends?", "Pizza parties and movie marathons."),
    ("What’s your biggest wish for the future?", "To live in a world where pizza is the only food."),
    ("What’s your ultimate fantasy?", "Living in a world where pizza is the only food group."),
    ("What’s your idea of a perfect Saturday?", "Cuddled up with pizza and a movie marathon."),
    ("What’s your biggest struggle in life?", "Choosing between too many pizza toppings."),
    ("Do you think we’ll ever figure out what it means to be human?", "Only if pizza is part of the definition."),
    ("What’s your favorite childhood memory?", "Eating pizza with friends."),
    ("What’s your idea of a perfect date?", "Pizza and a cozy movie night."),
    ("Why do we even bother with relationships?", "To have someone to blame for our bad life choices."),
    ("What’s your biggest regret?", "Not eating more pizza when I had the chance."),
    ("What’s your ultimate goal in life?", "To eat pizza in every country."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it involves pizza."),
    ("What’s your go-to comfort food?", "Pizza, obviously."),
    ("What’s your idea of a perfect vacation?", "Sitting on a beach with pizza and no responsibilities."),
    ("Why do we even have to face our fears?", "To eat pizza afterward as a reward."),
    ("What’s your biggest dream?", "To find a magical place where pizza never runs out."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it’s pizza-related."),
    ("What’s your favorite way to cope with stress?", "Pizza. Always pizza."),
    ("Why do we even bother trying to understand life?", "Because pizza makes everything better, even confusion."),
    ("What’s your ultimate goal?", "To become a pizza connoisseur and travel the world eating pizza."),
    ("What’s your idea of a perfect date?", "Pizza and a cozy movie night."),
    ("Why do we even have to deal with heartbreak?", "To remind us that pizza will always be there for us."),
    ("What’s your favorite thing about fall?", "Pumpkin spice lattes and the promise of pizza season."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it’s pizza-related."),
    ("What’s your biggest challenge?", "Resisting the urge to eat pizza at all times."),
    ("What’s your favorite way to be lazy?", "Binge-watching shows while lying on the couch."),
    ("Do you think we’ll ever live in harmony?", "Only if pizza is involved in the peace treaty."),
    ("What’s your favorite way to spend a rainy day?", "Cuddled up with pizza and a good movie."),
    ("Why do we need dreams?", "To escape the harsh reality of our lives, even if just for a moment."),
    ("What’s your biggest insecurity?", "That I’ll never find pizza that’s good enough."),
    ("What’s your biggest wish for the future?", "To live in a world where pizza is the only food."),
    ("What’s your ultimate goal in life?", "To eat pizza in every country."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it involves pizza."),
    ("What’s your idea of a perfect date?", "Pizza and a cozy movie night."),
    ("Why do we even have to deal with heartbreak?", "To remind us that pizza will always be there for us."),
    ("What’s your favorite thing about fall?", "Pumpkin spice lattes and the promise of pizza season."),
    ("Do you think we’ll ever discover the secret to happiness?", "Only if it’s pizza-related."),
    ("What’s your biggest challenge?", "Resisting the urge to eat pizza at all times."),
    ("What’s your favorite way to be lazy?", "Binge-watching shows while lying on the couch."),
    ("Do you think we’ll ever live in harmony?", "Only if pizza is involved in the peace treaty."),
    ("What’s your favorite way to spend a rainy day?", "Cuddled up with pizza and a good movie."),
    ("Why do we need dreams?", "To escape the harsh reality of our lives, even if just for a moment."),
    ("What’s your biggest insecurity?", "That I’ll never find pizza that’s good enough."),
]

conversation_flows = [
    ("yo ngl im horny asf", "same but my bf is sleep :("),
    ("yo should i go kill birds for fun?!", "NIGGA ARE YOU FUCKING CRAZY?"),
    ("yo this nigga above me is a pedophile", "lets act like it was me above you.."),
    ("i miss my bf", "no one gaf bitch"),
    ("yo my house just got raided", "shouldnt of been fucking on little kids :skull:"),
    ("YIM HUNGRY ASF", "yeah we know....."),
    ("yo why is my ex still texting me?", "cuz they miss the best thing that ever happened to them."),
    ("i just got dumped", "congrats, you’re free to be miserable alone now!"),
    ("im in jail lol", "guess you can’t say you’re bored now, huh?"),
    ("i cant sleep", "maybe if you stopped scrolling through your ex's posts..."),
    ("i hate my job", "quit, then cry about it later."),
    ("my life is a mess", "at least it’s entertaining for us."),
    ("why do people think im weird?", "because you are."),
    ("my crush doesn't like me back", "join the club, we're accepting new members."),
    ("i just found out my friend is a liar", "that's rich coming from you."),
    ("my cat just knocked over my drink", "sounds like it hates you."),
    ("im broke asf", "welcome to the club, we have hoodies."),
    ("my parents are annoying", "that’s just them being parents."),
    ("why does everyone hate me?", "maybe take a look in the mirror."),
    ("im so tired of life", "just wait until you get older; it only gets worse."),
    ("i have no friends", "because you scare everyone away."),
    ("school is dumb", "it’s training for real life—more dumb stuff."),
    ("i need to lose weight", "start by cutting the toxic people out of your life."),
    ("i can’t find my phone", "check your hand; it’s usually there."),
    ("i have no motivation", "just fake it till you make it."),
    ("my life is boring", "get a hobby or some drama, your choice."),
    ("i keep messing up", "some people are just destined to fail."),
    ("my dog hates me", "maybe it’s just tired of your drama."),
    ("im lonely", "get a dog; they don’t judge."),
    ("i want to be famous", "good luck, you need talent for that."),
    ("my friends are fake", "maybe they’re just reflecting your energy."),
    ("i hate socializing", "then why are you complaining about being alone?"),
    ("i have trust issues", "you shouldn't; nobody wants your secrets."),
    ("im scared of commitment", "that's why you're alone."),
    ("i just want to sleep all day", "we all do, but bills don’t pay themselves."),
    ("i feel like a failure", "join the club, membership is free."),
    ("my phone battery is dying", "sounds like your social life."),
    ("i think my partner is cheating", "welcome to paranoia 101."),
    ("im always broke", "maybe stop buying useless crap."),
    ("i wish i could disappear", "then do it, you’ll get attention."),
    ("my ex is dating someone else", "good, they deserve each other."),
    ("i can't take this anymore", "then don't. Make a change."),
    ("im sick of this drama", "then get off social media."),
    ("i can't believe i got ghosted", "happens to the best of us, deal with it."),
    ("why is everyone so fake?", "because they’re scared of being real."),
    ("im just here for the snacks", "and that’s why we love you."),
    ("i wish i was more confident", "then stop being a coward."),
    ("i just want to be happy", "stop expecting it to come to you."),
    ("why does life suck?", "it doesn’t; you just make it suck."),
    ("my crush is dating someone else", "and you thought you had a chance?"),
    ("i need a vacation", "from your own life, huh?"),
    ("i can’t believe they said that", "you can’t change what others think."),
    ("i’m always tired", "maybe stop staying up all night."),
    ("i can’t cook", "that’s what takeout is for."),
    ("why is dating so hard?", "maybe you should lower your standards."),
    ("i have too many regrets", "welcome to adulthood."),
    ("i’m scared of change", "change is the only constant; get used to it."),
    ("my friends don’t support me", "maybe because you don’t support them."),
    ("i miss the good old days", "they weren’t that good; you just remember them that way."),
    ("i’m too busy for friends", "then you’re too busy for fun."),
    ("everyone is so judgmental", "maybe because you give them something to judge."),
    ("i feel like giving up", "then just do it; nobody will notice."),
    ("why am i always the last to know?", "because you don’t pay attention."),
    ("my partner is so annoying", "then why are you still with them?"),
    ("i want to be a millionaire", "start by budgeting your current money."),
    ("i can’t find love", "you can’t find it if you’re looking for it."),
    ("i hate when people ignore me", "maybe try being less annoying."),
    ("i have no idea what to do with my life", "that’s your problem, not ours."),
    ("why can’t i get a break?", "because life isn’t fair."),
    ("i want to travel the world", "and you expect that to happen when?"),
    ("everyone is so fake these days", "maybe you’re just too real for them."),
    ("i feel so empty", "good, you might need a reset."),
    ("my family is so toxic", "and you still hang around them?"),
    ("why can’t i stick to a plan?", "because you lack discipline."),
    ("im tired of waiting", "then do something about it."),
    ("i can’t believe this is my life", "then change it; nobody else will."),
    ("why is everyone so sensitive?", "because they care about their feelings."),
    ("my dreams are unrealistic", "that’s why they’re called dreams."),
    ("i’m too shy to talk to anyone", "then don’t complain about being alone."),
    ("i hate my face", "then stop looking in the mirror."),
    ("i want to give up", "good, less competition for the rest of us."),
    ("im always in my head", "maybe stop overthinking everything."),
    ("i can’t handle this pressure", "welcome to adulting; it’s not easy."),
    ("i just want to be understood", "maybe try expressing yourself better."),
    ("my plans keep falling through", "that’s life; adapt."),
    ("im so bored", "then go do something; anything."),
    ("i feel like nobody cares", "that’s because you’re not that interesting."),
        ("why the fuck can't I catch a break?", "because life is a bitch, and so are you."),
    ("my friends are so fucking fake", "welcome to the club; everyone is a fraud."),
    ("i just got fired, fuck my life", "should’ve done your job instead of slacking off."),
    ("im tired of this shit", "then stop whining and do something."),
    ("why do i bother with these idiots?", "because you secretly love the drama."),
    ("everyone is pissing me off", "maybe it’s you that’s the problem."),
    ("i’m sick of my family’s bullshit", "then move the fuck out already."),
    ("im broke as hell", "stop wasting money on dumb shit."),
    ("i can't stand my coworkers", "just wait till you have to find new ones."),
    ("i want to punch my ex in the face", "at least it would be more fun than your breakup."),
    ("im always fucking tired", "maybe if you didn't stay up all night scrolling."),
    ("my life is a complete disaster", "join the fucking club; we meet on Wednesdays."),
    ("i hate everyone", "but you still hang around them, don’t you?"),
    ("i can't believe i trusted them", "that's on you for being so naive."),
    ("im just here for the drama", "because your life is too boring without it."),
    ("i want to disappear", "go ahead; nobody will miss your whiny ass."),
    ("why does everyone else get what they want?", "because they’re not sitting around crying like you."),
    ("im sick of playing nice", "then stop pretending to be something you're not."),
    ("i can't handle this shit anymore", "then just fucking quit; it’s that simple."),
    ("why do people keep lying to me?", "because you’re an easy target."),
    ("my life is a never-ending shitshow", "welcome to the real world."),
    ("i can't believe they ghosted me", "guess they couldn’t stand your bullshit."),
    ("i feel like a total loser", "that’s because you are."),
    ("im tired of being the nice one", "then stop being a doormat."),
    ("why can't i find someone decent?", "because decent people avoid your vibe."),
    ("im always getting hurt", "maybe stop trusting assholes."),
    ("my crush is dating someone else", "tough luck, you should’ve made a move."),
    ("i miss the good times", "they weren’t that great; you’re just reminiscing."),
    ("everyone is so fucking annoying", "and you’re not part of the problem?"),
    ("i can't believe how stupid i am", "well, at least you know it."),
    ("i feel like a burden", "because you are one."),
    ("im done with this shit", "then do something about it, stop whining."),
    ("my life is a joke", "and you're the punchline."),
    ("i wish people would just be real", "good luck finding that unicorn."),
    ("why do i keep screwing up?", "because you're a screw-up, deal with it."),
    ("i’m always the one to apologize", "stop being a fucking pushover."),
    ("everyone always leaves me", "because you’re exhausting."),
    ("i hate that bitch", "join the line, we all do."),
    ("im too fucking nice", "that’s your problem; grow a backbone."),
    ("i want to scream", "then do it; nobody gives a shit."),
    ("i feel so fucking alone", "maybe because you push people away."),
    ("why can't i just be happy?", "because happiness doesn’t come to crybabies."),
    ("i can’t stand these losers", "and yet you still hang around them."),
    ("im tired of this bullshit drama", "then why are you in the middle of it?"),
    ("i hate this fucking job", "then quit and find a new one."),
    ("everyone is a fucking idiot", "and you’re the biggest one."),
    ("i just want to punch something", "your pillow isn’t going to fight back."),
    ("i hate my life", "then change it instead of complaining."),
    ("why does everyone act like they care?", "because pretending is easier than facing reality."),
    ("im sick of pretending", "then stop being a coward and show your true self."),
    ("why can’t i just fit in?", "because you’re too weird."),
    ("im always getting let down", "that’s your life; get used to it."),
    ("my heart is always breaking", "that’s what happens when you fall for losers."),
    ("why do i have to deal with this?", "because you chose to be here."),
    ("i can't believe they said that shit to me", "you probably deserved it."),
    ("my head is spinning from all this drama", "then stop being in the middle of it."),
    ("i just want to escape", "then stop making excuses."),
    ("everyone else is having fun", "and you’re stuck complaining."),
    ("i wish i could be someone else", "you’ll just fuck that up too."),
    ("im tired of being used", "stop being such an easy target."),
    ("why am i always the one crying?", "because you need to toughen up."),
    ("i feel like shit", "maybe it’s because you’re acting like it."),
    ("my friends are toxic as fuck", "then why do you keep them around?"),
    ("i can’t trust anyone", "that’s because you can’t even trust yourself."),
    ("my love life is a disaster", "that’s what happens when you date idiots."),
    ("im so over this", "then do something about it."),
    ("everyone keeps talking shit", "that’s because you give them a reason."),
    ("i just want to be left alone", "then stop crying for attention."),
    ("i can’t believe they’re dating", "you should’ve made a move when you had the chance."),
    ("why do i even bother anymore?", "because you’re a masochist."),
    ("i hate being alone", "then stop pushing people away."),
    ("my life is a train wreck", "and you’re the conductor."),
    ("i want to be happy", "but you won’t put in the effort, will you?"),
    ("why can't i just have one good day?", "because you’re your own worst enemy."),
    ("i feel like im losing my mind", "that’s called reality hitting."),
]

user_responses = [
    "i could fucking care less {user}",
    "LMFAO CLOCK IT- {user}",
    "and you just ruined the mood {user}",
    "might aswell zip that lip {user}",
    "omg cutie heuy {user}",
    "om,ggg hiiiiii {user}",
    "bitch bye {user}"
]

active_tasks = {}

def human_typing_delay(text: str) -> float:
    return random.uniform(0.03, 0.02) * len(text)

async def simulate_typing(channel, text: str):
    delay = human_typing_delay(text)
    async with channel.typing():
        await asyncio.sleep(delay)

randomize_task = None
sesh = Session(client_identifier="chrome_115", random_tls_extension_order=True)


def change_profile_picture(image_path):
    headers = {
        "authority": "discord.com",
        "method": "PATCH",
        "scheme": "https",
        "accept": "*/*",
        "accept-encoding": "gzip, deflate, br",
        "accept-language": "en-US",
        "authorization": bot.http.token,  
        "origin": "https://discord.com",
        "sec-ch-ua": '"Not/A)Brand";v="99", "Brave";v="115", "Chromium";v="115"',
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) discord/1.0.9020 Chrome/108.0.5359.215 Electron/22.3.26 Safari/537.36",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "X-Debug-Options": "bugReporterEnabled",
        "X-Discord-Locale": "en-US",
        "X-Discord-Timezone": "Asia/Calcutta",
        "X-Super-Properties": "eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiRGlzY29yZCBDbGllbnQiLCJyZWxlYXNlX2NoYW5uZWwiOiJzdGFibGUiLCJjbGllbnRfdmVyc2lvbiI6IjEuMC45MDIwIiwib3NfdmVyc2lvbiI6IjEwLjAuMTkwNDUiLCJvc19hcmNoIjoieDY0IiwiYXBwX2FyY2giOiJpYTMyIiwic3lzdGVtX2xvY2FsZSI6ImVuLVVTIiwiYnJvd3Nlcl91c2VyX2FnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV09XNjQpIEFwcGxlV2ViS2l0LzUzNy4zNiAoS0hUTUwsIGxpa2UgR2Vja28pIGRpc2NvcmQvMS4wLjkwMjAgQ2hyb21lLzEwOC4wLjUzNTkuMjE1IEVsZWN0cm9uLzIyLjMuMjYgU2FmYXJpLzUzNy4zNiIsImJyb3dzZXJfdmVyc2lvbiI6IjIyLjMuMjYiLCJjbGllbnRfYnVpbGRfbnVtYmVyIjoyNDAyMzcsIm5hdGl2ZV9idWlsZF9udW1iZXIiOjM4NTE3LCJjbGllbnRfZXZlbnRfc291cmNlIjpudWxsLCJkZXNpZ25faWQiOjB9"
    }
    
    with open(image_path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode()
    
    payload = {
        "avatar": f"data:image/jpeg;base64,{image_data}"
    }

    response = sesh.patch("https://discord.com/api/v9/users/@me", json=payload, headers=headers)
    if response.status_code == 200:
        print("Profile picture changed successfully.")
    else:
        print(f"Error: {response.status_code}, {response.text}")

async def randomize_profile_picture(hours):
    if not os.path.exists('rotatepfp'):
        print("Error: 'rotatepfp' folder not found.")
        return
    
    while True:
        pfp_files = [file for file in os.listdir('rotatepfp') if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
        
        if not pfp_files:
            print("Error: No valid image files found in 'rotatepfp' folder.")
            break
        
        pfp_file = random.choice(pfp_files)
        file_path = os.path.join('rotatepfp', pfp_file)
        
        change_profile_picture(file_path)
        
        await asyncio.sleep(hours * 3600)

@bot.command()
async def phone(ctx, country_code: str, phone_number: str):
    try:
        raw_number = f"{country_code}{phone_number}"
        parsed_number = phonenumbers.parse(raw_number, None)
    except NumberParseException:
        await ctx.send("Invalid phone number format.")
        return

    if not phonenumbers.is_valid_number(parsed_number):
        await ctx.send(f"The phone number `{raw_number}` is invalid.")
        return

    country = geocoder.description_for_number(parsed_number, "en") or "Unknown"
    carrier_name = carrier.name_for_number(parsed_number, "en") or "Unknown"
    number_type = phonenumbers.number_type(parsed_number)

    number_type_str = {
        0: "Fixed Line",
        1: "Mobile",
        2: "Fixed or Mobile",
        3: "Toll Free",
        4: "Premium Rate",
        5: "Shared Cost",
        6: "VoIP",
        7: "Personal Number",
        8: "Pager",
        9: "UAN",
        10: "Voicemail"
    }.get(number_type, "Unknown")

    intl_number = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)

    # ANSI colored message
    message = f"""```ansi
       {green}Batman Phone Lookup{white}

{green}[{reset}1{green}]{red}Phone Number: {green}{intl_number}
{green}[{reset}2{green}]{red}Country: {green}{country}
{green}[{reset}3{green}]{red}Carrier: {green}{carrier_name}
{green}[{reset}4{green}]{red}Line Type: {green}{number_type_str}
```"""

    await ctx.send(message)



@bot.command()
async def autopfp(ctx, hours: int):
    await ctx.send(f"```Starting profile picture rotation every {hours} hour(s).```")
    await randomize_profile_picture(hours)

@bot.command()
async def autopfpend(ctx):
    global randomize_task
    if randomize_task:
        randomize_task.cancel()
        randomize_task = None
        await ctx.send("```Stopped randomizing profile picture.```")
    else:
        await ctx.send("```No active randomization task to stop.```")

status_rotation_active = False
emoji_rotation_active = False
current_status = ""
current_emoji = ""

@bot.command(name='autostatus2')
async def rotate_status(ctx, *, statuses: str):
    global status_rotation_active, current_status, current_emoji
    await ctx.message.delete()
    
    status_list = [s.strip() for s in statuses.split(',')]
    
    if not status_list:
        await ctx.send("```Please separate statuses by commas.```", delete_after=3)
        return
    
    current_index = 0
    status_rotation_active = True
    
    async def update_status_emoji():
        json_data = {
            'custom_status': {
                'text': current_status,
                'emoji_name': current_emoji
            }
        }

        custom_emoji_match = re.match(r'<a?:(\w+):(\d+)>', current_emoji)
        if custom_emoji_match:
            name, emoji_id = custom_emoji_match.groups()
            json_data['custom_status']['emoji_name'] = name
            json_data['custom_status']['emoji_id'] = emoji_id
        else:
            json_data['custom_status']['emoji_name'] = current_emoji

        async with aiohttp.ClientSession() as session:
            try:
                async with session.patch(
                    'https://discord.com/api/v9/users/@me/settings',
                    headers={'Authorization': bot.http.token, 'Content-Type': 'application/json'},
                    json=json_data
                ) as resp:
                    await resp.read()
            finally:
                await session.close()

    await ctx.send(f"```Status rotation started```")
    
    try:
        while status_rotation_active:
            current_status = status_list[current_index]
            await update_status_emoji()
            await asyncio.sleep(2)
            current_index = (current_index + 1) % len(status_list)
                
    finally:
        current_status = ""
        await update_status_emoji()
        status_rotation_active = False

@bot.command(name='autoemoji')
async def rotate_emoji(ctx, *, emojis: str):
    global emoji_rotation_active, current_emoji, status_rotation_active
    await ctx.message.delete()
    

    emoji_list = emojis.split()
    
    if not emoji_list:
        await ctx.send("```Please provide emojis separated by spaces.```", delete_after=3)
        return
    
    current_index = 0
    emoji_rotation_active = True
    
    async def update_status_emoji():
        json_data = {
            'custom_status': {
                'text': current_status,
                'emoji_name': current_emoji
            }
        }
        
        custom_emoji_match = re.match(r'<a?:(\w+):(\d+)>', current_emoji)
        if custom_emoji_match:
            name, emoji_id = custom_emoji_match.groups()
            json_data['custom_status']['emoji_name'] = name
            json_data['custom_status']['emoji_id'] = emoji_id
        else:
            json_data['custom_status']['emoji_name'] = current_emoji

        async with aiohttp.ClientSession() as session:
            try:
                async with session.patch(
                    'https://discord.com/api/v9/users/@me/settings',
                    headers={'Authorization': bot.http.token, 'Content-Type': 'application/json'},
                    json=json_data
                ) as resp:
                    await resp.read()
            finally:
                await session.close()

    await ctx.send(f"```Emoji rotation started```")
    
    try:
        while emoji_rotation_active:
            current_emoji = emoji_list[current_index]
            await update_status_emoji()
            await asyncio.sleep(8)
            current_index = (current_index + 1) % len(emoji_list)
                
    finally:
        current_emoji = ""
        await update_status_emoji()
        emoji_rotation_active = False

@bot.command(name='autostatus2end')
async def stop_rotate_status(ctx):
    global status_rotation_active
    status_rotation_active = False
    await ctx.send("```Status rotation stopped.```", delete_after=3)

@bot.command(name='autoemojiend')
async def stop_rotate_emoji(ctx):
    global emoji_rotation_active
    emoji_rotation_active = False
    await ctx.send("```Emoji rotation stopped.```", delete_after=3)



laz_wordlist = [
    "# {mention}\n # you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck you fucking suck ",
    "# {mention}\n # I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO I WOULD LOVE TO BEHEAD YOU AGAIN LMFAO ",
    "# {mention}\n # DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED DONT BREAK NOW WE JUST STARTED ",
    "# {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser {name1} idk you fucking loser  ",
    "# {name1} your my fucking bitch {name1} your my fucking bitchyour my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch your my fucking bitch ",
    "# {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard {name2} your a nobody retard ",
    "# {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr {name2} your my weakest jr ",
    "# {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you {name2} i dont fucking know you "
]

laz_tasks = {}
laz_running = {}

async def send_laz_with_token(token, message_index, ctx, user, name1, name2):
    try:
        if message_index >= len(laz_wordlist):
            message_index = 0
            
        message = laz_wordlist[message_index]
        message = message.replace("{mention}", user.mention)
        message = message.replace("{name1}", name1)
        if name2:
            message = message.replace("{name2}", name2)
        else:
            if "{name2}" in message:
                return message_index, None
                
        headers = {"authorization": token}
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"https://discord.com/api/v9/channels/{ctx.channel.id}/messages",
                headers=headers,
                json={"content": message}
            ) as response:
                if response.status == 403:
                    print(f'[ERROR] Token {token[-4:]} is forbidden')
                    return message_index, "forbidden"
                elif response.status == 200:
                    return message_index + 1, "success"
                return message_index, "retry"
                    
    except Exception as e:
        return message_index, "retry"

@bot.command()
async def laz(ctx, user: discord.User, name1: str, name2: str = None):
    await ctx.message.delete()
    
    if ctx.channel.id in laz_running and laz_running[ctx.channel.id]:
        await ctx.send("```Laz command already running in this channel```")
        return
        
    laz_running[ctx.channel.id] = True
    channel_id = ctx.channel.id
    valid_tokens = set(loads_tokens())
    valid_tokens.add(bot.http.token)
    
    async def send_laz_messages(token):
        message_index = 0
        headers = {
            'Authorization': token,
            'Content-Type': 'application/json'
        }
        
        while laz_running.get(channel_id, False) and token in valid_tokens:
            try:
                if message_index >= len(laz_wordlist):
                    message_index = 0
                    
                message = laz_wordlist[message_index]
                formatted_message = (message
                    .replace("{mention}", user.mention)
                    .replace("{name1}", name1)
                    .replace("{name2}", name2 if name2 else "")
                )
                
                payload = {'content': formatted_message}
                
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        f'https://discord.com/api/v9/channels/{channel_id}/messages',
                        headers=headers,
                        json=payload
                    ) as resp:
                        if resp.status == 200:
                            print(f"Message sent successfully with token: {token[-4:]}")
                            message_index += 1
                            await asyncio.sleep(random.uniform(0.225, 0.555))
                        elif resp.status == 429:
                            retry_after = random.uniform(3, 5)
                            print(f"Rate limited. Waiting {retry_after:.2f}s...")
                            await asyncio.sleep(retry_after)
                            continue
                        elif resp.status == 403:
                            print(f"Token {token[-4:]} is invalid (403). Removing from rotation.")
                            valid_tokens.remove(token)
                            break
                        else:
                            print(f"Error sending message: Status {resp.status}")
                            await asyncio.sleep(random.uniform(3, 5))
                            continue
                            
            except Exception as e:
                print(f"Error in laz task: {str(e)}")
                await asyncio.sleep(random.uniform(3, 5))
                continue
    
    tasks = []
    for token in valid_tokens:
        task = bot.loop.create_task(send_laz_messages(token))
        tasks.append(task)
    
    laz_tasks[channel_id] = tasks
    await ctx.send("```Laz spam started. Use .endlaz to stop.```")

@bot.command()
async def endlaz(ctx):
    channel_id = ctx.channel.id
    
    if channel_id not in laz_running or not laz_running[channel_id]:
        try:
            await ctx.message.delete()
        except:
            pass
        await ctx.send("```No laz command running in this channel```")
        return
    
    laz_running[channel_id] = False
    
    if channel_id in laz_tasks:
        for task in laz_tasks[channel_id]:
            task.cancel()
        del laz_tasks[channel_id]
    
    try:
        await ctx.message.delete()
    except:
        pass
        
    try:
        await ctx.send("```Stopped laz command```")
    except:
        pass

async def send_laz_with_token(token, message_index, ctx, user, name1, name2):
    try:

        if message_index >= len(laz_wordlist):
            message_index = 0
            
        message = laz_wordlist[message_index]
        message = message.replace("{mention}", user.mention)
        message = message.replace("{name1}", name1)
        if name2:
            message = message.replace("{name2}", name2)
        else:
            if "{name2}" in message:
                return message_index, None
                
        headers = {
            "authorization": token
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"https://discord.com/api/v9/channels/{ctx.channel.id}/messages",
                headers=headers,
                json={"content": message}
            ) as response:
                if response.status == 403:
                    print(f'Token {token[-4:]} is forbidden')
                    return message_index, "forbidden"
                elif response.status == 429:
                    data = await response.json()
                    retry_after = data.get('retry_after', 5)
                    print(f'Token {token[-4:]} rate limited, retry in {retry_after:.2f}s')
                    return message_index, retry_after
                elif response.status == 200:
                    print(f'Token {token[-4:]} sent message: {message[:30]}...')
                    return message_index + 1, "success"
                else:
                    print(f'Token {token[-4:]} failed with status {response.status}')
                    return message_index, "error"
                    
    except Exception as e:
        print(f'[ERROR] Token {token[-4:]} error: {str(e)}')
        return message_index, "error"



anti_last_words = [
    "LAST WORD FOR",
    "LAST",
    "last word for",
    "Lasts for",
    "L A S T ",
    "L @ S T ",
    "LAASTT",
    "LASSTT",
    "LASTS",
    "LAST WORDED",
    "last word?",
    "last word",
    "any last word?"
]

antilast_enabled = False

antilast_data = {
    "whitelisted_users": set(),
    "whitelisted_channels": set(),
    "webhook_url": None
}

def save_antilast_data():
    with open('@antilast.json', 'w') as f:
        json.dump({
            "whitelisted_users": list(antilast_data["whitelisted_users"]),
            "whitelisted_channels": list(antilast_data["whitelisted_channels"]),
            "webhook_url": antilast_data["webhook_url"],
            "enabled": antilast_enabled
        }, f, indent=4)

def load_antilast_data():
    global antilast_enabled
    try:
        with open('@antilast.json', 'r') as f:
            data = json.load(f)
            antilast_data["whitelisted_users"] = set(data.get("whitelisted_users", []))
            antilast_data["whitelisted_channels"] = set(data.get("whitelisted_channels", []))
            antilast_data["webhook_url"] = data.get("webhook_url")
            antilast_enabled = data.get("enabled", False)
    except (FileNotFoundError, json.JSONDecodeError):

        antilast_data["whitelisted_users"] = set()
        antilast_data["whitelisted_channels"] = set()
        antilast_data["webhook_url"] = None
        antilast_enabled = False
        save_antilast_data()


@bot.group(invoke_without_command=True)
async def antilast(ctx):
    await ctx.send("""```
Anti Last Commands
antilast toggle <on/off>
antilast whitelist <id>
antilast channel <id>
antilast webhook <url>
antilast config
```""")

@antilast.command()
async def toggle(ctx, state: str = None):
    global antilast_enabled
    if state not in ['on', 'off']:
        await ctx.send("```Please choose 'on' or 'off'```")
        return
        
    antilast_enabled = state == 'on'
    save_antilast_data()
    await ctx.send(f"```Anti last word {state}```")

@antilast.command()
async def whitelist(ctx, user_id: str):
    antilast_data["whitelisted_users"].add(user_id)
    save_antilast_data()
    await ctx.send(f"```Added user {user_id} to whitelist```")

@antilast.command()
async def channel(ctx, channel_id: str):
    antilast_data["whitelisted_channels"].add(channel_id)
    save_antilast_data()
    await ctx.send(f"```Added channel {channel_id} to whitelist```")

@antilast.command()
async def webhook(ctx, webhook_url: str):
    antilast_data["webhook_url"] = webhook_url
    save_antilast_data()
    await ctx.send("```Updated webhook URL```")

@antilast.command()
async def config(ctx):
    config = f"""```
Antilast Configuration:
Whitelisted Users: {', '.join(antilast_data["whitelisted_users"]) or 'None'}
Whitelisted Channels: {', '.join(antilast_data["whitelisted_channels"]) or 'None'}
Webhook: {'Set' if antilast_data["webhook_url"] else 'Not Set'}```"""
    await ctx.send(config)

load_antilast_data()

    
    
repeat_tokens = []
repeat_delay = 1.0
repeat_enabled = False
repeat_folder = "repeat"

@bot.group(invoke_without_command=True)
async def repeat(ctx):
    if ctx.invoked_subcommand is None:
        await ctx.send("""```ansi
Repeat Command Group
repeat start [num_tokens] - Start auto repeat
repeat stop              - Stop auto repeat
repeat delay <seconds>   - Set message delay
repeat status           - Show current status```""")

@repeat.command(name="start")
async def repeat_start(ctx, num_tokens: int = None):
    global repeat_tokens, repeat_enabled
    
    if repeat_enabled:
        await ctx.send("```Auto repeat is already running```")
        return

    if not os.path.exists(repeat_folder):
        os.makedirs(repeat_folder)

    status_msg = await ctx.send("```Verifying tokens...```")
    
    async def verify_token(token):
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"https://discord.com/api/v9/channels/{ctx.channel.id}",
                    headers={"authorization": token}
                ) as resp:
                    if resp.status == 200:
                        return token
        except:
            return None

    all_tokens = loads_tokens()
    tasks = [verify_token(token) for token in all_tokens]
    verified_tokens = await asyncio.gather(*tasks)
    working_tokens = [t for t in verified_tokens if t]

    if not working_tokens:
        await status_msg.edit(content="```No working tokens found```")
        return

    if num_tokens and num_tokens < len(working_tokens):
        repeat_tokens = random.sample(working_tokens, num_tokens)
    else:
        repeat_tokens = working_tokens

    with open(f"{repeat_folder}/active_tokens.txt", "w") as f:
        f.write("\n".join(repeat_tokens))

    repeat_enabled = True
    await status_msg.edit(content=f"```Auto repeat enabled with {len(repeat_tokens)} tokens\nDelay: {repeat_delay}s```")

@repeat.command(name="stop")
async def repeat_stop(ctx):
    global repeat_enabled
    if not repeat_enabled:
        await ctx.send("```Auto repeat is not running```")
        return
    
    repeat_enabled = False
    await ctx.send("```Auto repeat disabled```")

@repeat.command(name="delay")
async def repeat_delay_cmd(ctx, delay: float):
    global repeat_delay
    if delay < 0.1:
        await ctx.send("```Delay must be at least 0.1 seconds```")
        return
    
    repeat_delay = delay
    await ctx.send(f"```Repeat delay set to {delay}s```")

@repeat.command(name="status")
async def repeat_status(ctx):
    status = f"""```ansi
Repeat Status
Enabled: {repeat_enabled}
Active Tokens: {len(repeat_tokens)}
Current Delay: {repeat_delay}s```"""
    await ctx.send(status)


@bot.group(invoke_without_command=True)
async def autokill(ctx, user: discord.User = None):
    if ctx.invoked_subcommand is None:
        if not user:
            await ctx.send("```Please mention a user```")
            return
            
        user_id = str(ctx.author.id)
        if user_id not in autokill_messages or not autokill_messages[user_id]:
            await ctx.send("```No messages configured. Use $autokill add <message> to add messages```")
            return
            
        autokill_status[ctx.author.id] = {
            'running': True,
            'target': user
        }
        
        used_messages = set()
        messages_sent = 0
        
        print(f"\n=== Starting Autokill Command ===")
        print(f"Target User: {user.name}")
        
        async def send_message_group(channel):
            nonlocal used_messages, messages_sent
            
            available_messages = [msg for msg in autokill_messages[user_id] if msg not in used_messages]
            if not available_messages:
                used_messages.clear()
                available_messages = autokill_messages[user_id]
                print("\n=== Refreshing message list ===\n")
            
            message = random.choice(available_messages)
            used_messages.add(message)
            
            try:
                full_message = f"{user.mention} {message.replace('{username}', user.display_name)}"
                await channel.send(full_message)
                messages_sent += 1
                print(f"Message sent ({messages_sent}): {message}")
                
            except Exception as e:
                print(f"\nError sending message: {str(e)}")
        
        try:
            while (ctx.author.id in autokill_status and 
                autokill_status[ctx.author.id]['running']):
                
                available_channels = []
                
                for channel in ctx.guild.text_channels:
                    if channel.permissions_for(ctx.guild.me).send_messages:
                        available_channels.append(channel)
                
                if available_channels:
                    random.shuffle(available_channels)
                    
                    for channel in available_channels:
                        await send_message_group(channel)
                        await asyncio.sleep(random.uniform(1.5, 3.5))
                    
                    await asyncio.sleep(random.uniform(5, 10))
                
        finally:
            if ctx.author.id in autokill_status:
                autokill_status[ctx.author.id]['running'] = False
                del autokill_status[ctx.author.id]
        
        print("\n=== Autokill Stopped ===\n")

@autokill.command(name="add")
async def add_kill_message(ctx, *, message: str):
    user_id = str(ctx.author.id)
    if user_id not in autokill_messages:
        autokill_messages[user_id] = []
    
    autokill_messages[user_id].append(message)
    await ctx.send(f"```Added message: {message}```")
    save_kill_messages()

@autokill.command(name="remove")
async def remove_kill_message(ctx, index: int):
    user_id = str(ctx.author.id)
    if user_id not in autokill_messages or not autokill_messages[user_id]:
        await ctx.send("```No messages configured```")
        return
        
    if 1 <= index <= len(autokill_messages[user_id]):
        removed = autokill_messages[user_id].pop(index-1)
        await ctx.send(f"```Removed message: {removed}```")
        save_kill_messages()
    else:
        await ctx.send(f"```Invalid index. Use .autokill list to see message indices```")

@autokill.command(name="list")
async def list_kill_messages(ctx):
    user_id = str(ctx.author.id)
    if user_id not in autokill_messages or not autokill_messages[user_id]:
        await ctx.send("```No messages configured```")
        return
        
    message_list = "\n".join(f"{i+1}. {msg}" for i, msg in enumerate(autokill_messages[user_id]))
    await ctx.send(f"```Your configured messages:\n\n{message_list}```")

@autokill.command(name="clear")
async def clear_kill_messages(ctx):
    user_id = str(ctx.author.id)
    if user_id in autokill_messages:
        autokill_messages[user_id] = []
        await ctx.send("```Cleared all messages```")
        save_kill_messages()
    else:
        await ctx.send("```No messages configured```")

@autokill.command(name="stop")
async def stop_autokill(ctx):
    if ctx.author.id in autokill_status:
        autokill_status[ctx.author.id]['running'] = False
        del autokill_status[ctx.author.id]
        await ctx.send("```Stopped autokill```")
    else:
        await ctx.send("```Autokill is not running```")

def save_kill_messages():
    with open('autokill_config.json', 'w') as f:
        json.dump(autokill_messages, f)

def load_kill_messages():
    global autokill_messages
    try:
        with open('autokill_config.json', 'r') as f:
            autokill_messages = json.load(f)
    except FileNotFoundError:
        autokill_messages = {}


STAT_RESPONSES = {
    'rizz_levels': ['-9999', '-∞', 'ERROR: NOT FOUND', 'Below Zero', 'Nonexistent', 'Windows 95'],
    'bitches': ['0', '-1', 'Negative', 'None', 'Error 404', 'Imaginary'],
    'grass_status': ['Never Touched', 'What is Grass?', 'Allergic', 'Grass Blocked', 'Touch Pending'],
    'karma_levels': ['-999', '-∞', 'Rock Bottom', 'Below Sea Level', 'Catastrophic'],
    'cringe_levels': ['Maximum', '∞%', 'Over 9000', 'Critical', 'Terminal', 'Beyond Science'],
    'final_ratings': ['MASSIVE L', 'CRITICAL FAILURE', 'TOUCH GRASS ASAP', 'SYSTEM FAILURE', 'FATAL ERROR'],
    

    'time_spent': ['25/8', '24/7/365', 'Unhealthy Amount', 'Too Much', 'Always Online'],
    'nitro_status': ['Begging for Gifted', 'None (Too Broke)', 'Expired', 'Using Fake Nitro'],
    'friend_types': ['All Bots', 'Discord Kittens', 'Fellow Basement Dwellers', 'Alt Accounts'],
    'pfp_types': ['Anime Girl', 'Genshin Character', 'Stolen Art', 'Discord Default'],
    
    'relationship_status': ['Discord Mod', 'Forever Alone', 'Dating Discord Bot', 'Married to Anime'],
    'dating_success': ['404 Not Found', 'Task Failed', 'Loading... (Never)', 'Error: No Data'],
    'red_flags': ['Too Many to Count', 'Infinite', 'Yes', 'All of Them', 'Database Full'],
    'dm_status': ['Left on Read', 'Blocked', 'Message Failed', 'Seen-zoned']
}

@bot.command()
async def stats(ctx, user: discord.User):
    loading = await ctx.send(f"```Loading stats for {user.name}...```")
    
    stats = f"""STATS FOR {user.name}:
    
Rizz Level: {choice(STAT_RESPONSES['rizz_levels'])}
Bitches: {choice(STAT_RESPONSES['bitches'])}
Grass Touched: {choice(STAT_RESPONSES['grass_status'])}
Discord Karma: {choice(STAT_RESPONSES['karma_levels'])}
Touch Grass Rating: {randint(0, 2)}/10
Cringe Level: {choice(STAT_RESPONSES['cringe_levels'])}
L's Taken: {randint(999, 9999)}+
W's Taken: {randint(-1, 0)}
    
FINAL RATING: {choice(STAT_RESPONSES['final_ratings'])}"""
    
    await asyncio.sleep(2)
    await loading.edit(content=f"```{stats}```")

@bot.command()
async def discordreport(ctx, user: discord.User):
    loading = await ctx.send(f"```Generating Discord report card for {user.name}...```")
    
    report = f"""DISCORD REPORT CARD FOR {user.name}:

Time Spent: {choice(STAT_RESPONSES['time_spent'])}
Grass Touched: {choice(STAT_RESPONSES['grass_status'])}
Discord Nitro: {choice(STAT_RESPONSES['nitro_status'])}
Server Count: {randint(100, 999)}
DMs: {choice(['Empty', 'All Blocked', 'Only Bots', 'Bot Spam'])}
Friends: {choice(STAT_RESPONSES['friend_types'])}
Profile Picture: {choice(STAT_RESPONSES['pfp_types'])}
Custom Status: {choice(['Cringe', 'Bot Generated', 'Anime Quote', 'Discord Kitten'])}
    
FINAL GRADE: F{'-' * randint(1, 5)}
NOTE: {choice(['Parents Disowned', 'Touch Grass Immediately', 'Seek Help', 'Grass is Green'])}"""
    
    await asyncio.sleep(2)
    await loading.edit(content=f"```{report}```")

@bot.command()
async def relationship(ctx, user: discord.User):
    loading = await ctx.send(f"```Analyzing {user.name}'s relationship stats...```")
    
    report = f"""RELATIONSHIP REPORT FOR {user.name}:

Relationship Status: {choice(STAT_RESPONSES['relationship_status'])}
Dating Success: {choice(STAT_RESPONSES['dating_success'])}
Rizz Level: {choice(STAT_RESPONSES['rizz_levels'])}
Red Flags: {choice(STAT_RESPONSES['red_flags'])}
DM Success Rate: {choice(STAT_RESPONSES['dm_status'])}
Dating Pool: {choice(['Discord Kittens', 'Discord Mods', 'Body Pillows', 'AI Chatbots'])}
Last Date: {choice(['Never', 'In Dreams', 'With AI', 'Error 404'])}
    
FINAL RATING: {choice(['MAIDENLESS', 'CRITICALLY SINGLE', 'TOUCH GRASS REQUIRED', 'RELATIONSHIP.EXE NOT FOUND'])}
SUGGESTION: {choice(['DELETE DISCORD', 'GRASS NEEDS TOUCHING', 'SEEK THERAPY', 'RESTART LIFE'])}"""
    
    await asyncio.sleep(2)
    await loading.edit(content=f"```{report}```")


@bot.command()
async def dripcheck(ctx, user: discord.User):
    loading = await ctx.send(f"```Analyzing {user.name}'s drip...```")
    
    UNSPLASH_ACCESS_KEY = "KOKZn5RF1jHrAUyaj3Q5c2FaKFpGCv5iaZhACmFnWLs"
    search_terms = ["bad fashion", "worst outfit", "terrible clothes", "weird clothing"]
    
    try:
        async with aiohttp.ClientSession() as session:
            search_term = random.choice(search_terms)
            url = f"https://api.unsplash.com/photos/random?query={search_term}&client_id={UNSPLASH_ACCESS_KEY}"
            
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    image_url = data['urls']['regular']
                    
                    report = f"""DRIP INSPECTION FOR {user.name}:

Drip Level: Sahara Desert
Style Rating: Windows 95
Outfit Score: Walmart Clearance
Swag Meter: Empty
Freshness: Expired
Trend Rating: Internet Explorer
Fashion Sense: Colorblind
    
DRIP STATUS: CRITICALLY DRY
RECOMMENDATION: FACTORY RESET

Actual Fit Reference: 👇"""
                    
                    await loading.edit(content=f"```{report}```")
                    await ctx.send(image_url)
                else:
                    await loading.edit(content=f"```{report}```")
    except Exception as e:
        print(f"Error fetching image: {e}")
        await loading.edit(content=f"```{report}```")


ladder_messages = [
    "frail bitch LOL",
    "this nigga is disgusting",
    "tired yet?",
    "yo {username} i can go all day LMFAO",
    "# DONT DOZZ OFF RETARD",
    " 'nice autopaster'🤡 ",
    "did i break your ego yet?",
    "YO {username} YOUR MY BITCH LOL",
    "# DONT GET DROWNED PUSSY",
    "LETS GO FOR HOURS RETARD",
    "nigga we dont fwu?",
    "disgusting fucking slut",
    "# DONT SLIT YOUR WRISTS NOW",
    "faggot loser",
    "come die",
    "ILL RIP YOUR FUCKING JAW OUT",
    "# LOOOOOOOOOOOOL",
    "{username} icl your a bitch",
    "insecure fuck LOL",
    "this nigga was caught using a voice changer",
    "dont stumble when i talk to you",
    "# SPEAK UP FUCKING FAGGOT",
    "soybean smelly ass nigga",
    "whatever you claimK",
    "# LOOOOL DIE IN /ROSTER FAGGOT",
    "COME MEET YOUR MATCH RETARD",
    "BREAK UNDER THE PRESSURE",
    "fat indian ass nigga tryba step?",
    "convert this sluts language to english",
    "# LMAOOOOOOO",
    "{username}",
    "nigga ur ass"
]

popout_status = {}


@bot.command()
async def autotag(ctx):
    global running
    if ctx.author.id != bot.user.id:
        return

    if not running:
        running = True
        await ctx.send("```GLDR started.```")
        asyncio.create_task(rotate_tags())
    else:
        await ctx.send("```GLDR Already running.```")

@bot.command()
async def autotagend(ctx):
    global running
    if ctx.author.id != bot.user.id:
        return

    if running:
        running = False
        await ctx.send("```GLDR Stopped.```")
    else:
        await ctx.send("```GLDR Not running.```")


@bot.command()
async def popout(ctx, user: discord.User):
    await ctx.message.delete()   
    if not user:
        await ctx.send("```Please mention a user```")
        return
        
    popout_status[ctx.author.id] = {
        'running': True,
        'target': user
    }
    
    used_messages = set()
    all_messages = ladder_messages.copy()
    tokens_list = load_tokens()
    active_tokens = []
    
    print("\n=== Starting Popout Command ===")
    print(f"Target User: {user.name}#{user.discriminator}")
    print("Checking tokens...")
    
    for token in tokens_list:
        if len(active_tokens) >= 5:
            print("\nKUROMI WAS HERE | pop out pussy 😂")
            break
            
        headers = {
            'Authorization': token,
            'Content-Type': 'application/json'
        }
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f'https://discord.com/api/v9/channels/{ctx.channel.id}', headers=headers) as resp:
                    if resp.status == 200:
                        await asyncio.sleep(0.5)
                        try:
                            client = discord.Client()
                            await client.login(token, bot=False)
                            channel = await client.fetch_channel(ctx.channel.id)
                            
                            active_tokens.append({
                                'token': token,
                                'client': client,
                                'channel': channel
                            })
                            print(f"[+] Token {token[-4:]} ready ({len(active_tokens)}/5)")                           
                        except:
                            print(f"[-] Token {token[-4:]} failed to initialize")
                            if 'client' in locals():
                                await client.close()
                    else:
                        print(f"[-] Token {token[-4:]} no access")
        except Exception as e:
            print(f"[-] Token {token[-4:]} error: {str(e)}")
            
        await asyncio.sleep(0.5)
            
            
    if not active_tokens:
        await ctx.send("```No valid tokens with channel access available```")
        return

    print(f"\nWorking Tokens: {len(active_tokens)}")
    current_token_index = 0
    messages_sent = 0

    async def send_message_group():
        nonlocal current_token_index, used_messages, messages_sent
        
        messages_to_send = []
        for _ in range(4):
            available_messages = [msg for msg in all_messages if msg not in used_messages]
            if not available_messages:
                used_messages.clear()
                available_messages = all_messages
                print("\n=== Refreshing list. \n")
            
            message = random.choice(available_messages)
            used_messages.add(message)
            messages_to_send.append(message)

        messages_to_send = [msg.replace("{username}", user.display_name) for msg in messages_to_send]

        current_token = active_tokens[current_token_index]
        try:
            print(f"\n=== Using Token {current_token_index + 1}/{len(active_tokens)} ===")
            
            channel = current_token['channel']
            
            for message in messages_to_send:
                await channel.send(message)
                messages_sent += 1
                print(f"Message sent ({messages_sent}/4): {message}")
                await asyncio.sleep(random.uniform(0.55555, .8888888))
            
            if messages_sent >= 4:
                messages_sent = 0
                current_token_index = (current_token_index + 1) % len(active_tokens)
                print(f"\nKUROMI WAS HERE | Switching to new token {current_token_index + 1}/{len(active_tokens)}")
                
        except Exception as e:
            print(f"\n!!! Unexpected Error {current_token_index + 1}: {str(e)} !!!")
            current_token_index = (current_token_index + 1) % len(active_tokens)
            messages_sent = 0

    try:
        while ctx.author.id in popout_status and popout_status[ctx.author.id]['running']:
            await send_message_group()
            await asyncio.sleep(0.1)
    finally:
        for token_data in active_tokens:
            try:
                if token_data['client']:
                    await token_data['client'].close()
            except:
                pass

    print("\n🔪= killed that hoe ass nigga 😂 =🗡️\n")


pronoun_rotation_task = None
channel_rotation_task = None
@bot.command()
async def autopronoun(ctx, *pronouns):
    global pronoun_rotation_task

    if pronoun_rotation_task and pronoun_rotation_task.is_running():
        pronoun_rotation_task.cancel()
        await ctx.send("```Stopped previous pronoun rotation.```")

    if not pronouns:
        await ctx.send("```Please provide at least two pronouns to rotate.```")
        return

    pronoun_rotation_task = PronounRotationTask(ctx, pronouns)
    pronoun_rotation_task.start()
    await ctx.send(f"```Started rotating pronouns: {', '.join(pronouns)}```")

@bot.command()
async def autopronounend(ctx):
    global pronoun_rotation_task

    if pronoun_rotation_task and pronoun_rotation_task.is_running():
        pronoun_rotation_task.cancel()
        await ctx.send("```Stopped rotating pronouns.```")
    else:
        await ctx.send("```No pronoun rotation task running.```")

class PronounRotationTask:
    def __init__(self, ctx, pronouns):
        self.ctx = ctx
        self.pronouns = pronouns
        self.index = 0

    def start(self):
        self.task = asyncio.create_task(self.rotate_pronouns())

    def cancel(self):
        self.task.cancel()

    def is_running(self):
        return not self.task.done()

    async def rotate_pronouns(self):
        headers = {
            "Authorization": bot.http.token,
            "Content-Type": "application/json"
        }
        url_api_info = "https://discord.com/api/v9/users/%40me/profile"

        while True:
            try:
                current_pronoun = self.pronouns[self.index]
                self.index = (self.index + 1) % len(self.pronouns)

                response = requests.patch(url_api_info, headers=headers, json={"pronouns": current_pronoun})

                if response.status_code == 200:
                    print(f"Pronoun updated to: {current_pronoun}")
                else:
                    print(f"Failed to update pronoun: {response.status_code} - {response.json()}")
                    break

                await asyncio.sleep(8)

            except Exception as e:
                await self.ctx.send(f"```An error occurred: {e}```")
                break


rotate_bio_task = None
bio_phrases = []
bio_index = 0

@bot.command()
async def autobio(ctx, *phrases):
    global rotate_bio_task, bio_phrases, bio_index

    if not phrases:
        await ctx.send("```Usage: $autobio <text1> <text2> <text3> ...```")
        return

    bio_phrases = phrases
    bio_index = 0

    if rotate_bio_task and not rotate_bio_task.done():
        rotate_bio_task.cancel()

    rotate_bio_task = asyncio.create_task(bio_rotator())
    await ctx.send("```Started rotating bio.```")

async def bio_rotator():
    global bio_index

    headers = {
        "Content-Type": "application/json",
        "Authorization": bot.http.token
    }
    url_api_info = "https://discord.com/api/v9/users/%40me/profile"

    while bio_phrases:
        new_bio = {"bio": bio_phrases[bio_index]}

        try:
            response = requests.patch(url_api_info, headers=headers, json=new_bio)
            if response.status_code == 200:
                print(f"Bio updated to: {bio_phrases[bio_index]}")
            else:
                print(f"Failed to update bio: {response.status_code} - {response.json()}")

            bio_index = (bio_index + 1) % len(bio_phrases)

        except Exception as e:
            print(f"An error occurred: {e}")
            return
        await asyncio.sleep(8)

@bot.command()
async def autobioend(ctx):
    global rotate_bio_task

    if rotate_bio_task and not rotate_bio_task.done():
        rotate_bio_task.cancel()
        rotate_bio_task = None
        await ctx.send("```Stopped rotating bio.```")
    else:
        await ctx.send("```No bio rotation task is running.```")


SPOTIFY_CLIENT_ID = '4a48f6f0c2594b2ba04560dc9a81c1bd'
SPOTIFY_CLIENT_SECRET = 'e81001326b8e47c19f974d2e60a2998f'
SPOTIFY_REDIRECT_URI = 'http://localhost:8888/callback'  
SCOPE = "user-read-playback-state user-modify-playback-state"

spotify_client = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIFY_CLIENT_ID,
    client_secret=SPOTIFY_CLIENT_SECRET,
    redirect_uri=SPOTIFY_REDIRECT_URI,
    scope=SCOPE
))
@bot.command()
async def spotify(ctx, action=None, *args):
    if not action:
        await ctx.send("Usage: `$spotify <unpause/pause/next/prev/volume/current/play/shuffle/addqueue/repeat>`")
        return

    try:
        if action.lower() == "unpause":
            spotify_client.start_playback()
            await ctx.send("``` Resumed playback.```")

        elif action.lower() == "pause":
            spotify_client.pause_playback()
            await ctx.send("```Paused playback.```")

        elif action.lower() == "next":
            spotify_client.next_track()
            await ctx.send("```Skipped to next track.```")

        elif action.lower() == "prev":
            spotify_client.previous_track()
            await ctx.send("```Reverted to previous track.```")

        elif action.lower() == "volume":
            try:
                volume = int(args[0])
                if 0 <= volume <= 100:
                    spotify_client.volume(volume)
                    await ctx.send(f"```Volume set to {volume}%.```")
                else:
                    await ctx.send("```Volume must be between 0 and 100.```")
            except (ValueError, IndexError):
                await ctx.send("```Usage: $spotify volume <0-100>```")

        elif action.lower() == "current":
            current_track = spotify_client.current_playback()
            if current_track and current_track['item']:
                track_name = current_track['item']['name']
                artists = ", ".join([artist['name'] for artist in current_track['item']['artists']])
                await ctx.send(f"``` Now Playing: \n{track_name} by {artists}```")
            else:
                await ctx.send("```No track currently playing.```")

        elif action.lower() == "play":
            query = " ".join(args)
            if query:
                results = spotify_client.search(q=query, type="track", limit=1)
                tracks = results.get('tracks', {}).get('items')
                if tracks:
                    track_uri = tracks[0]['uri']
                    spotify_client.start_playback(uris=[track_uri])
                    await ctx.send(f"```Now Playing: {tracks[0]['name']} by {', '.join([artist['name'] for artist in tracks[0]['artists']])}```")
                else:
                    await ctx.send("```No results found for that song.```")
            else:
                await ctx.send("```Usage: $spotify play <song name> to play a specific song.```")

        elif action.lower() == "shuffle":
            if args and args[0].lower() in ['on', 'off']:
                state = args[0].lower()
                if state == "on":
                    spotify_client.shuffle(True)
                    await ctx.send("```Shuffle mode turned on.```")
                else:
                    spotify_client.shuffle(False)
                    await ctx.send("```Shuffle mode turned off.```")
            else:
                await ctx.send("```Usage: $spotify shuffle <on/off> to toggle shuffle mode.```")

        elif action.lower() == "addqueue":
            query = " ".join(args)
            if query:
                results = spotify_client.search(q=query, type="track", limit=1)
                tracks = results.get('tracks', {}).get('items')
                if tracks:
                    track_uri = tracks[0]['uri']
                    spotify_client.add_to_queue(track_uri)
                    await ctx.send(f"```Added {tracks[0]['name']} by {', '.join([artist['name'] for artist in tracks[0]['artists']])} to the queue.```")
                else:
                    await ctx.send("```No results found for that song.```")
            else:
                await ctx.send("```Usage: $spotify addqueue <song name> to add a song to the queue.```")

        elif action.lower() == "repeat":
            if args and args[0].lower() in ['track', 'context', 'off']:
                state = args[0].lower()
                if state == "track":
                    spotify_client.repeat("track")
                    await ctx.send("```Repeat mode set to track.```")
                elif state == "context":
                    spotify_client.repeat("context")
                    await ctx.send("```Repeat mode set to context.```")
                else:
                    spotify_client.repeat("off")
                    await ctx.send("```Repeat mode turned off.```")
            else:
                await ctx.send("```Usage: $spotify repeat <track/context/off> to set the repeat mode.```")

        else:
            await ctx.send("```Invalid action. Use .spotify <unpause/pause/next/prev/volume/current/play/shuffle/addqueue/repeat>```")

    except spotipy.SpotifyException as e:
        await ctx.send(f"```Error controlling Spotify: {e}```")


@bot.command()
async def massleavegc(ctx):
    await ctx.message.edit(
        content=f"```Are you sure? Send y to confirm, anything else will cancel.```"
    )

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        msg = await bot.wait_for("message", check=check, timeout=30.0)
    except asyncio.TimeoutError:
        await ctx.message.edit(content=f"```Timed out. Please try again.```")
        return

    if msg.content.lower() == "y":
        await msg.delete()
        for dm in bot.private_channels:
            if dm.type == discord.ChannelType.group:
                try:
                    await dm.leave()
                except Exception as e:
                    print(e)
                    pass

                await asyncio.sleep(1)

        await ctx.message.edit(content=f"```Successfully Left all groups.```")
    else:
        await ctx.message.edit(content=f"```Cancelled.```")


@bot.command()
@require_password()
async def massblockfriends(ctx):
    await ctx.send("```now started blocking all of your friends CLOSE THE BOT IF U WANNA CANCEL THIS...```")
    try:
        friends = await bot.user.relationships()
        for f in friends:
            try:
                await f.block()
                await asyncio.sleep(1)
            except:
                pass
        await ctx.send("```You Blocked all friends (time to get off discord and actually do something cool gng :>).```")
    except Exception as e:
        await ctx.send(f"```error : {e}```")


@bot.command()
@require_password()
async def massunaddfriends(ctx):
    await ctx.send("```now removing all your nonexisting friends...```")

    try:
        friends = await bot.user.relationships()
        for f in friends:
            try:
                await f.delete()
                await asyncio.sleep(1)
            except:
                pass
        await ctx.send("```unfriended all.```")
    except Exception as e:
        await ctx.send(f"```error : {e}```")


@bot.command()
@require_password()
async def countdown(ctx, sec: int):
    await ctx.send(f"counter started: `{sec}` seconds")
    for i in range(sec, 0, -1):
        await ctx.send(f"`{i}`")
        await asyncio.sleep(1)
    await ctx.send("# gg times up twin")

@bot.command()
@require_password()
async def massleaveservers(ctx):
    await ctx.send("```Leaving all severs if u wanna stop this just close the bot or whatever your hosting it on...```")
    try:
        for guild in bot.guilds:
            await guild.leave()
            await asyncio.sleep(0.5)
        await ctx.send("```successfully left all servers.```")
    except Exception as e:
        await ctx.send(f"```error : {e}```")

@bot.command()
@require_password()
async def gcn(ctx, *, name):
    try:
        await ctx.channel.edit(name=name)
        await ctx.send(f"```successfully set group name to {name}```")
    except Exception as e:
        await ctx.send(f"```error : {e}```")


@bot.command()
@require_password()
async def autochat(ctx):
    global active_tasks

    if len(tokens) < 2:
        await ctx.send("```Need at least 2 tokens to create fake activity```")
        return

    active_tasks = {}
    conversation_groups = []
    used_tokens = set()

    available_tokens = tokens.copy()
    random.shuffle(available_tokens)
    
    while len(available_tokens) >= 2:
        group_size = min(random.randint(2, 4), len(available_tokens))
        group = [available_tokens.pop(0) for _ in range(group_size)]
        used_tokens.update(group)
        conversation_groups.append(group)

    async def send_message(token, content, reply_to=None):
        await simulate_typing(ctx.channel, content)

        headers = {
            "authorization": token.strip(),
            "content-type": "application/json",
            "user-agent": "Mozilla/5.0"
        }

        payload = {"content": content}
        if reply_to:
            payload["message_reference"] = {"message_id": reply_to.id}

        async with aiohttp.ClientSession() as session:
            try:
                async with session.post(
                    f'https://discord.com/api/v9/channels/{ctx.channel.id}/messages',
                    headers=headers,
                    json=payload
                ) as resp:
                    if resp.status == 429:
                        retry_after = float((await resp.json()).get('retry_after', 5))
                        print(f"[RATELIMIT] Token: {token[-4:]} | Waiting: {retry_after}s")
                        await asyncio.sleep(retry_after)
                        return False
                    elif resp.status == 403:
                        print(f"[INVALID] Token invalid: {token[-4:]}")
                        return None
                    elif resp.status == 200:
                        print(f"[SUCCESS] Message sent with token: {token[-4:]}")
                        return True
                    else:
                        print(f"[ERROR] Failed to send message with token: {token[-4:]} (Status: {resp.status})")
                        return False
            except Exception as e:
                print(f"[ERROR] Exception for token {token[-4:]}: {str(e)}")
                return False

    async def group_conversation(group_tokens):
        valid_tokens = group_tokens.copy()
        used_convos = []

        while True:
            try:
                if len(valid_tokens) < 2:
                    print("[ERROR] Not enough valid tokens in group")
                    return

                if len(used_convos) == len(conversation_flow):
                    used_convos.clear()

                index = random.choice([i for i in range(len(conversation_flow)) if i not in used_convos])
                used_convos.append(index)

                conv = conversation_flow[index]
                speakers = random.sample(valid_tokens, min(len(valid_tokens), 3))

                for i, message in enumerate(conv):
                    speaker = speakers[i % len(speakers)]
                    result = await send_message(speaker, message)
                    if result is None and speaker in valid_tokens:
                        valid_tokens.remove(speaker)
                        continue
                    await asyncio.sleep(random.uniform(1.5, 3.2))  # realistic pacing

                # Chance to respond to a user message
                if random.random() < 0.25:
                    def check(m): return not m.author.bot and m.channel == ctx.channel
                    try:
                        msg = await bot.wait_for('message', timeout=10.0, check=check)
                        if random.random() < 0.35:
                            response = random.choice(user_responses).format(user=msg.author.name)
                            await send_message(random.choice(valid_tokens), response, reply_to=msg)
                    except asyncio.TimeoutError:
                        pass

                await asyncio.sleep(random.uniform(18, 35))  # delay between rounds

            except Exception as e:
                print(f"[ERROR] Conversation error: {str(e)}")
                await asyncio.sleep(5)

    status_msg = await ctx.send("```Starting fake activity...```")

    for group in conversation_groups:
        task = asyncio.create_task(group_conversation(group))
        active_tasks[group[0]] = task
        await asyncio.sleep(random.uniform(1.5, 2.5))

    await status_msg.edit(content=f"""```ansi
Fake Activity Started
Active groups : {len(conversation_groups)}
Tokens involved: {len(used_tokens)}
Use '$autochatend' to stop```""")

@bot.command()
@require_password()
async def autochatend(ctx):
    global active_tasks
    if active_tasks:
        for task in active_tasks.values():
            task.cancel()
        active_tasks.clear()
        await ctx.send("```Stopped auto chatting```")
    else:
        await ctx.send("```No activity running```")


@bot.command()
@require_password()
async def autotrap(ctx, user: discord.Member = None):
    if user is None:
        return await ctx.send("```Usage: $autotrap @user```")

    author_id = ctx.author.id

    # If already running, stop it
    if trap_flags.get(author_id, False):
        trap_flags[author_id] = False
        task = trap_tasks.get(author_id)
        if task:
            task.cancel()
            trap_tasks.pop(author_id, None)
        return await ctx.send("```Stopped auto-trapping```")

    trap_flags[author_id] = True

    async def trap_task():
        headers = {
            "authorization": config['token'],
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) discord/1.0.9020 Chrome/108.0.5359.215 Electron/22.3.26 Safari/537.36",
            "content-type": "application/json"
        }

        await ctx.send(f"```Started auto-trapping {user.name}```")

        while trap_flags.get(author_id):
            try:
                proxy = await get_working_proxy() if proxy_enabled else None

                async with await create_proxy_session() as session:
                    async with session.put(
                        f'https://discord.com/api/v9/channels/{ctx.channel.id}/recipients/{user.id}',
                        headers=headers,
                        proxy=proxy,
                        ssl=False  # Only if absolutely required
                    ) as resp:

                        if resp.status == 429:
                            retry = random.uniform(1.0, 3.0)
                            await asyncio.sleep(retry)
                            continue
                        elif resp.status == 403:
                            await ctx.send("```❌ Cannot add user (missing permissions)```")
                            trap_flags[author_id] = False
                            return
                        elif resp.status not in (204, 200):
                            print(f"Unexpected status: {resp.status}")
                
                await asyncio.sleep(random.uniform(0.2, 0.4))

            except asyncio.CancelledError:
                break
            except Exception as e:
                print(f"Error in trap task: {e}")
                await asyncio.sleep(1)

    # Launch the task
    task = asyncio.create_task(trap_task())
    trap_tasks[author_id] = task


@bot.command(name='trapmercy')
@require_password()
async def stop_trap(ctx):
    author_id = ctx.author.id

    if not trap_flags.get(author_id, False):
        return await ctx.send("```No active auto-trap running```")

    trap_flags[author_id] = False
    task = trap_tasks.get(author_id)
    if task:
        task.cancel()
        trap_tasks.pop(author_id, None)

    await ctx.send("```Stopped auto-trapping```")


@bot.command(aliases=["rekt"])
@require_password()
async def karma(ctx):
    await ctx.message.delete()
    for channel in list(ctx.guild.channels):
        try:
            await channel.delete()
        except:
            pass
    try:
        await ctx.guild.edit(
            name="KNo Mercy",
            description="corny",
            reason="you corny",
            icon="https://cdn.discordapp.com/attachments/1299281530845138976/1372910620193853561/b8bdbfda32ad7ce23315e99484b52223.png?ex=68287e27&is=68272ca7&hm=cabebba6e0fa0de060c71ffa5ee447cbb9a02c581082d71525588f785215d930&",
            banner=None
        )
    except:
        pass
    for _i in range(40):
        await ctx.guild.create_text_channel(name="no-mercy")


@bot.command()
@require_password()
async def ping(ctx):
    latency = bot.latency
    await ctx.send(f"```Pong: {round(latency * 1000)}ms```")

@bot.command()
@require_password()
async def uptime(ctx):
    now = datetime.datetime.utcnow()
    delta = now - start_time
    days, remainder = divmod(int(delta.total_seconds()), 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)
    await ctx.send(f"""```
UPTIME : {days}d {hours}h {minutes}m {seconds}s
```""")


@bot.command()
@require_password()
async def ss(ctx):
    await ctx.message.delete()
    with mss.mss() as sct:
        screenshot = sct.grab(sct.monitors[1])
        filename = f"{ss_folder}/screenshot_{len(os.listdir(ss_folder)) + 1}.png"
        mss.tools.to_png(screenshot.rgb, screenshot.size, output=filename)
        await ctx.send("```Saved screenshot.```")

@bot.command()
@require_password()
async def sspaste(ctx):
    await ctx.message.delete()
    files = sorted(os.listdir(ss_folder), key=lambda f: os.path.getmtime(os.path.join(ss_folder, f)))
    if not files:
        await ctx.send("``` No screenshot found.```")
        return
    path = os.path.join(ss_folder, files[-1])
    await ctx.send(file=discord.File(path))


@bot.command()
@require_password()
async def kys(ctx, user: discord.User):
    try:
        with open("death.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
        for line in lines:
            await ctx.send(f"{user.mention} {line.strip()}")
            await asyncio.sleep(0.5)
    except Exception as e:
        await ctx.send(f"error please contact @j4j: {e}")

@bot.command()
@require_password()
async def court(ctx, user: discord.User):
    try:
        with open("court.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
        for line in lines:
            await ctx.send(f"{user.mention} {line.strip()}")
            await asyncio.sleep(0.5)
    except Exception as e:
        await ctx.send(f"error: {e}")

@bot.command()
@require_password()
async def thrax(ctx, user: discord.User):
    try:
        with open("thrax2.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
        for line in lines:
            await ctx.send(f"{user.mention} {line.strip()}")
            await asyncio.sleep(0.5)
    except Exception as e:
        await ctx.send(f"error : {e}")

@bot.command()
@require_password()
async def jews(ctx):
    await ctx.message.delete()
    await ctx.send("YOUR ALL FUCKING JEWS. GO FUCK YOURSELF")
    await ctx.send("https://www.gtvflyers.com/wp-content/uploads/2023/08/Every-Single-Aspect-of-Disney-is-Jewish-1.jpg")

@bot.command()
@require_password()
async def sex(ctx, *, user: discord.User):
    await ctx.send(f"# {user.mention} bend over bbg")
    await ctx.send(f"""```
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣤⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣿⣿⣿⣿⣿⣿⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⠀< me⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢿⣿⣿⣿⣿⣿⣿⣿⡿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠻⠿⠿⠿⠟⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣶⣿⣿⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⣿⣿⣿⣿⣿⣿⣿⣷⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠀⠀⠀⠀⠐⠒⠠⠠⢀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣸⣿⣿⣿⣿⣿⣿⣿⣿⡟⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠄⠐⠀⢀⣤⣶⣾⣿⣶⣶⣤⡀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⣿⣿⣿⡿⠀⠘⢿⣿⣿⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⡄⠀
⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⠇⠀⠀⠈⠻⣿⣿⣿⣿⣆⠀⠀⠀⢀⠀⠀⠀⠀⢰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀ < {user}
⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⣀⣤⣶⣶⣌⠻⣿⣿⣿⣷⡄⠀⠀⠀⠀⠀⠀⣸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀
⠀⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣿⣿⣿⣿⠁⣰⣿⣿⣿⣿⣿⣦⣙⢿⣿⣿⣿⠄⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠟⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢿⣿⣿⣿⣿⣿⣿⠀⣿⣿⣿⣿⣿⣿⣿⣿⣦⣹⣟⣫⣼⣿⣿⣶⣿⣿⣿⣿⣿⣿⣯⡉⠉⠉⠁⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠐⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⣿⣿⣿⣿⣿⡆⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⡇⠀⢻⣿⣿⣿⣿⣿⡇⠀⠀⠈⠉⠉⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⠉⠀⠀⠀⠀⠀⠀⠀
⠀⣠⣴⣶⣶⣶⣶⣶⣶⣾⣿⣿⣿⣿⣿⡇⠀⠸⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠹⢿⣿⣿⢿⣿⣿⣿⡿⠀⠀⠀⠀⠀⠀⠀⠀
⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⢰⣶⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣧⣄⣐⣀⣀⣀⣀⣀⡀
⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⢸⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⠀⠀⠉⠉⠙⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠁⠛⠛⠛⠛⠛⠛⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠁
```
""")


@bot.command()
@require_password()
async def autopin(ctx, user: discord.User):
    autopin_targets[ctx.channel.id] = user.id
    autopin_enabled.add(ctx.channel.id)
    await ctx.send(f"```now started auto pinning {user} message```")

@bot.command()
@require_password()
async def autopinend(ctx):
    autopin_targets.pop(ctx.channel.id, None)
    autopin_enabled.discard(ctx.channel.id)
    await ctx.send("```auto-pinning cleared```")


@bot.command()
@require_password()
async def masspoll(ctx, times: int = 5):
    global stopper
    stopper = False

    url = f"https://discord.com/api/v9/channels/{ctx.channel.id}/messages"
    headers = {
        "authorization": config['token'],  # Your user token (not bot)
        "x-super-properties": getxsuper(),
        "user-agent": "Mozilla/5.0",
        "content-type": "application/json"
    }

    poll_data = {
        "content": "",
        "tts": False,
        "poll": {
            "question": {"text": "$RAIDED$"},
            "duration": 24,  # 1h
            "layout_type": 1,
            "allow_multiselect": True,
            "answers": [
                {"poll_media": {"text": "retard aura"}},
                {"poll_media": {"text": "66666666666666666666666"}},
                {"poll_media": {"text": "stfu son"}}
            ]
        }
    }

    for i in range(times):
        if stopper:
            break
        requests.post(url=url, headers=headers, json=poll_data)
        await asyncio.sleep(0)


@bot.command(aliases=["masschannels", "masschannel"])
@require_password()
async def ctc(ctx):
    await ctx.message.delete()
    for _i in range(50):
        try:
            await ctx.guild.create_text_channel(name="😭😭😭😭")
        except:
            return

@bot.command(aliases=["massvoicechannels", "massvoicechannel"])
@require_password()
async def cvc(ctx):
    await ctx.message.delete()
    for _i in range(50):
        try:
            await ctx.guild.create_voice_channel(name="NO-MERCY-LOL")
        except:
            return

@bot.command()
@require_password()
async def edate(ctx, user: discord.User):
    await ctx.send(f"# {user.mention} can we honestly e date? you’re so beautiful. You always make me laugh, you always make me smile. You literally make me want to become a better person... I really enjoy every moment we spend together. My time has no value unless its spent with you. I tell everyone of my irls how awesome you are. Thank you for being you. Whenever you need someone to be there for you, know that i’ll always be right there by your side. I love you so much. I don’t think you ever realize how amazing you are sometimes. Life isn’t as fun when you’re not around. You are truly stunning. I want you to be my soulmate. I love the way you smile, your eyes are absolutely gorgeous. If I had a star for everytime you crossed my mind i could make the entire galaxy. Your personality is as pretty as you are and thats saying something. I love you, please date me. I am not even calling it e dating anymore because I know we will meet soon enough heart OK I ADMIT IT I LOVE YOU OK i hecking love you and it breaks my heart when i see you play with someone else or anyone commenting in your profile i just want to be your girlfriend and put a heart in my profile linking to your profile and have a walltext of you commenting cute things i want to play video games talk in discord all night and watch a movie together but you just seem so uninsterested in me it hecking kills me and i cant take it anymore i want to remove you but i care too much about you so please i’m begging you to eaither love me back or remove me and never contact me again it hurts so much to say this because i need you by my side but if you dont love me then i want you to leave because seeing your icon in my friendlist would kill me everyday of my pathetic life.")


@bot.command()
@require_password()
async def afkcheck(ctx, user: discord.User, count: int):
    global afk_checking
    if afk_checking:
        await ctx.send("```AFK check is already running twin```")
        return

    afk_checking = True
    await ctx.send(f"AFK CHECK SON {count} SEC LEFT {user.mention} ```COME DIE TO KUROMI```")
    await ctx.message.delete()

    for i in range(1, count + 1):
        if not afk_checking:
            await ctx.send("💔")
            return
        await ctx.send(f"{user.mention} | {i} ```WHERE ARE YOU AT PEDO COME AND DO SUM LOL```")
        await asyncio.sleep(1.3)  # Adjust delay for spam speed

    afk_checking = False
    await ctx.send(f"{user.mention} THIS LARP FOLDED LOL")
    await ctx.send(f"he dead ggs")


@bot.command()
@require_password()
async def corny(ctx, user: discord.User):
    slang = [
        "im black",
        "ur blocked n canceled 🤡",
        "ur poor lol",
        "this you? you indian pedophilic fuck",
        "😭",
        "up a band broke dork i run ur shitty com"
    ]
    await ctx.send(f"{user.mention} {random.choice(slang)}")

@bot.command(name="protection")
@require_password()
async def _protection(ctx):
    try:
        with open("protection.txt", "r", encoding="utf-8") as f:
            names = f.readlines()

        while True:
            for name in names:
                await ctx.channel.edit(name=name.strip())
                await asyncio.sleep(2)
    except Exception as e:
        await ctx.send(f"error please contact @j4j: {e}")

@bot.command()
@require_password()
async def exile(ctx, user: discord.User):
    global protection_running
    protection_running = True
    channel_id = ctx.channel.id

    try:
        with open("token.txt", "r") as f:
            tokens = [line.strip() for line in f if line.strip()]
    except:
        await ctx.send("`token.txt` missing.")
        return

    try:
        with open("protection.txt", "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
            protection_messages = lines
            protection_groupchat = lines
    except:
        await ctx.send("`protection.txt` missing.")
        return

    class SharedCounter:
        def __init__(self):
            self.value = 1
            self.lock = asyncio.Lock()

        async def increment(self):
            async with self.lock:
                current = self.value
                self.value += 1
                return current

    shared_counter = SharedCounter()

    async def send_message(token):
        headers = {
            'Authorization': token,
            'Content-Type': 'application/json'
        }
        last_send_time = 0
        backoff_time = 0.1

        while protection_running:
            try:
                current_time = time.time()
                time_since_last = current_time - last_send_time
                if time_since_last < backoff_time:
                    await asyncio.sleep(backoff_time - time_since_last)

                message = random.choice(protection_messages)
                count = await shared_counter.increment()

                payload = {
                    'content': f"{message} {user.mention}\n```{count}```\nROSTER WAS HERE```"
                }

                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        f'https://discord.com/api/v9/channels/{channel_id}/messages',
                        headers=headers,
                        json=payload
                    ) as resp:
                        if resp.status == 200:
                            print(f"[+] Message sent by {token[-4:]}")
                            last_send_time = time.time()
                        elif resp.status == 429:
                            retry_after = float((await resp.json()).get('retry_after', 1))
                            print(f"[!] Rate limit {token[-4:]} for {retry_after}s")
                            await asyncio.sleep(retry_after)
                        else:
                            print(f"[!] Failed to send with {token[-4:]} — {resp.status}")
                            await asyncio.sleep(0)

                await asyncio.sleep(random.uniform(0, 0.0001))

            except Exception as e:
                print(f"[!] Error in message task ({token[-4:]}): {e}")
                await asyncio.sleep(1)

    async def change_name(token):
        headers = {
            'Authorization': token,
            'Content-Type': 'application/json'
        }
        last_change_time = 0
        backoff_time = 0.5

        while protection_running:
            try:
                current_time = time.time()
                time_since_last = current_time - last_change_time
                if time_since_last < backoff_time:
                    await asyncio.sleep(backoff_time - time_since_last)

                gc_name = random.choice(protection_groupchat)
                count = await shared_counter.increment()

                payload = {
                    'name': f"{gc_name}"
                }

                async with aiohttp.ClientSession() as session:
                    async with session.patch(
                        f'https://discord.com/api/v9/channels/{channel_id}',
                        headers=headers,
                        json=payload
                    ) as resp:
                        if resp.status == 200:
                            print(f"[+] GC name changed by {token[-4:]}")
                            last_change_time = time.time()
                        elif resp.status == 429:
                            retry_after = float((await resp.json()).get('retry_after', 1))
                            print(f"[!] Name rate limit {token[-4:]}: {retry_after}s")
                            await asyncio.sleep(retry_after)
                        else:
                            print(f"[!] Name change failed for {token[-4:]} — {resp.status}")
                            await asyncio.sleep(0)

                await asyncio.sleep(random.uniform(0, 0.0001))

            except Exception as e:
                print(f"[!] error please contact @j4j: ({token[-4:]}): {e}")
                await asyncio.sleep(1)

    message_tasks = [send_message(token) for token in tokens]
    name_tasks = [change_name(token) for token in tokens]
    all_tasks = message_tasks + name_tasks

    protection_tasks[channel_id] = asyncio.gather(*all_tasks)
    await ctx.send("```i own you.```")


@bot.command()
@require_password()
async def exileend(ctx):
    global protection_running
    protection_running = False
    await ctx.send("```exile is now stopped```")


# Task to continuously send insults
async def pl_task_function(channel, target):
    """
    Continuously send insults to the target in the given channel.
    """
    while True:
        try:
            # Prepare a batch of 10 insults
            batch = random.sample(insults, 10)

            # Format messages for the target
            messages = [
                f"# _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n  #  {insult} \n {target.mention if hasattr(target, 'mention') else target}"
                for insult in batch
            ]

            
            await asyncio.gather(*(channel.send(message) for message in messages))

           
            await asyncio.sleep(0.5)  

        except Exception as e:
            print(f"Error occurred during insult loop: {e}")
            await asyncio.sleep(0.01)  

@bot.command(name="flood")
@require_password()
async def pack2(ctx, user: discord.User = None):
    global pl_task
    await ctx.message.delete()

    if user is None:
        await ctx.send("```mention a user to flood```")
        return

    if pl_task and not pl_task.done():
        await ctx.send("```flood is already active```")
        return

    channel = ctx.channel  # Get the current channel

    # Start the flooding task
    pl_task = asyncio.create_task(pl_task_function(channel, user))


@bot.command(name="floodend")
@require_password()
async def sa(ctx):
    global pl_task

    if pl_task and not pl_task.done():
        pl_task.cancel()
        pl_task = None
        await ctx.send("```flood has been stopped```")
    else:
        await ctx.send("```No active flood to stop.```")


@bot.command()
@require_password()
async def murder(ctx, user: discord.User):
    await ctx.message.delete()

    try:
        with open("thrax.txt", "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("thrax.txt not found twin.")
        return

    for line in lines:
        try:
            await ctx.send(f"{user.mention} {line}")
            await asyncio.sleep(1)  # 1 second delay per line
        except Exception as e:
            print(f"[murder error] {e}")


@bot.command()
@require_password()
async def murderfast(ctx, user: discord.User):
    await ctx.message.delete()

    try:
        with open("thrax.txt", "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("thrax.txt not found twin.")
        return

    for line in lines:
        try:
            await ctx.send(f"{user.mention} {line}")
        except Exception as e:
            print(f"[murderfast error] {e}")


@bot.command(name='ladder')
@require_password()
async def ldr(ctx, member: discord.Member = None):
    global ldr_task


    target = member if member else ctx.author


    await ctx.message.delete()




    async def send_messages():
        while True:
            try:
                
                random.shuffle(bane)

                
                for line in bane:
                   
                    formatted_message = '\n'.join([f"# {word}" for word in line.split()]) + f"\n{target.mention}\n ```DONT FOLD```"

                    
                    if isinstance(ctx.channel, discord.DMChannel): 
                        await ctx.author.send(formatted_message)
                    else:  # Group Chats and Servers
                        await ctx.send(formatted_message)

                    
                    await asyncio.sleep(0.1)

               
                random.shuffle(bane)  

            except asyncio.CancelledError:
                
                print("Task has been canceled.")
                break
            except Exception as e:
                
                print(f"An error occurred: {e}")
                await asyncio.sleep(1)  


    ldr_task = bot.loop.create_task(send_messages())



@bot.command(name='ladderend')
@require_password()
async def stop_ldr(ctx):
    global ldr_task

    if ldr_task and not ldr_task.done():

        ldr_task.cancel()
        await ctx.send("```ladder has been stoped```")
    else:
        await ctx.send("```ladderend havent been active```")


@bot.command()
@require_password()
async def sgc(ctx):

    await ctx.message.delete()
    await ctx.send("```Group chat name changer started```")

    global running


    running = True  # Start the renaming process

    try:
        # Get the channel from the context
        channel: discord.abc.GuildChannel = ctx.channel

        if channel is None:
            await ctx.send('Could not find the specified channel.')
            return

        # Read names from the file
        if not os.path.exists('gc.txt'):
            await ctx.send('The file gc.txt does not exist. gng create one')
            return

        with open('gc.txt', 'r') as file:
            names = [line.strip() for line in file if line.strip()]

        if not names:
            await ctx.send('No names found in gc.txt. gng.')
            return

        count = 0

        async def rename_channel():
            nonlocal count
            while running:
                new_name = f"{names[count % len(names)]} x{count}"
                try:
                    await channel.edit(name=new_name)
                except discord.Forbidden:
                    await ctx.send("I do not have permission to rename this channel.")
                    break
                except discord.HTTPException as http_error:
                    await ctx.send(f"HTTP error occurred: {http_error}")
                    break
                except Exception as e:
                    await ctx.send(f"Error renaming channel: {e}")
                    break
                count += 1

        # Use asyncio.gather to run rename_channel concurrently
        await asyncio.gather(rename_channel())

    except Exception as e:
        await ctx.send(f'An error occurred: {e}')
    finally:
        running = False  # Stop the renaming process

@bot.command()
@require_password()
async def sgcend(ctx):


    await ctx.message.delete()
    global running

    running = False 
    await ctx.send("```Group chat name changer stopped```")

        
@bot.command()
@require_password()
async def maltreact(ctx, user: discord.User, *, emojis):
    global reacting_alt, reacting_task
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

    reacting_task = bot.loop.create_task(watch_user())

@bot.command()
@require_password()
async def maltreactend(ctx):
    global reacting_alt, reacting_task
    reacting_alt = False
    if reacting_task:
        reacting_task.cancel()
        reacting_task = None
    await ctx.send("```ansi\n[31mStopped multi alt reacting```")
    await ctx.message.delete()

# actual react function
async def react_with_token(token, channel_id, message_id, emoji):
    url = f"https://discord.com/api/v10/channels/{channel_id}/messages/{message_id}/reactions/{emoji}/@me"
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    async with session.put(url, headers=headers) as resp:
        if resp.status == 204:
            print(f"Reacted successfully with token.")
        else:
            print(f"Failed to react. Status: {resp.status}")

@bot.command()
@require_password()
async def mreact(ctx, user: discord.User, *, emojis):
    global reacting, session
    if reacting:
        await ctx.send("```Already reacting..```")
        return

    channel_id = ctx.channel.id
    config = load_config()
    main_token = config['token']
    alt_tokens = load_tokens()
    all_tokens = [main_token] + alt_tokens  # put main bot + all alts

    session = aiohttp.ClientSession()
    reacting = True
    emoji_list = emojis.split()

    await ctx.send(f"```ansi\n[31mStarting multi-react on {user.mention}...```")

    async def watch_user():
        while reacting:
            async for message in ctx.channel.history(limit=5):
                if message.author.id == user.id:
                    for emoji in emoji_list:
                            await asyncio.gather(*(react_with_token(token, channel_id, message.id, emoji) for token in all_tokens))
                    break
            await asyncio.sleep(0.1)  # every 2 seconds

    bot.loop.create_task(watch_user())


def download_audio(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'quiet': True,
        'no_warnings': True,
        'outtmpl': '-',
        'default_search': 'ytsearch',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
        }],
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        audio_url = info['url']
        audio_data = requests.get(audio_url, stream=True).raw
        return AudioSegment.from_file(audio_data)

def play_song(song):
    global current_playback, paused
    paused = False
    current_playback = play_audio(song)

    while current_playback.is_playing():
        if paused:
            current_playback.pause()
        else:
            current_playback.resume()
        asyncio.run(asyncio.sleep(0.1))

async def play_next(ctx):
    if song_queue:
        url = song_queue.pop(0)
        song = download_audio(url)
        threading.Thread(target=play_song, args=(song,)).start()
        await ctx.send(f"```Now playing: {url}```")
    else:
        await ctx.send("```Queue is empty.```")

@bot.command()
async def mplay(ctx, *, url):
    if not url:
        await ctx.send("```Usage: $mplay <url>```")
        return

    song_queue.append(url)
    await ctx.message.delete()
    await ctx.send(f"```Added to queue: {url}```")

    if not current_playback or not current_playback.is_playing():
        await play_next(ctx)

@bot.command()
async def mpause(ctx):
    global paused
    await ctx.message.delete()
    if current_playback and current_playback.is_playing():
        paused = True
        await ctx.send("```Paused.```")

@bot.command()
async def mresume(ctx):
    global paused
    await ctx.message.delete()
    if current_playback:
        paused = False
        await ctx.send("```Resumed.```")

@bot.command()
async def mstop(ctx):
    await ctx.message.delete()
    if current_playback:
        current_playback.stop()
        await ctx.send("```Stopped.```")

@bot.command()
async def mskip(ctx):
    await ctx.message.delete()
    if current_playback:
        current_playback.stop()
        await play_next(ctx)
        await ctx.send("```Skipped.```")

@bot.command()
async def mqueue(ctx):
    await ctx.message.delete()
    if song_queue:
        queue_list = "\n".join(f"{i+1}. {url}" for i, url in enumerate(song_queue))
        await ctx.send(f"```ansi\n{red} Queue:\n{queue_list}```")
    else:
        await ctx.send("```Queue is empty.```")

@bot.command()
async def mclear(ctx):
    await ctx.message.delete()
    song_queue.clear()
    await ctx.send("```Cleared queue.```")

@bot.command()
async def mexitmusic(ctx):
    await ctx.message.delete()
    if current_playback:
        current_playback.stop()
    song_queue.clear()
    await ctx.send("```Music player stopped.```")

@bot.command()
@require_password()
async def mreactend(ctx):
    global reacting, session
    reacting = False
    if session:
        await session.close()
    await ctx.send("```ansi\n[31mStopped multi-react.```")

@bot.command()
@require_password()
async def cmdhelp(ctx, command: str = None):
    cog = bot.get_cog('HelpCog')
    if not cog:
        await ctx.send("```Error: Help system not loaded properly```")
        return
        
    if command is None:
        await ctx.send("```Usage: $cmdhelp <command>\nExample: $cmdhelp kill```")
        return
        
    help_text = await cog.get_command_help(command)
    await ctx.send(help_text)


@bot.command()
@require_password()
async def rape(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```Usage: $rape <@user>```")
        return

    methods = ["kidnap", "drive by"]
    cars = ["black van", "white van", "milfs mini van", "rolls royce", "bmw m3"]
    locations = ["penthouse", "backrooms", "cotton field", "kink house"]
    people = ["winner", "chief keef", "suki", "DOOM-JUSTICE", "summrs", "diary", "hitler", "osama"]

    method = random.choice(methods)
    car = random.choice(cars)
    location = random.choice(locations)
    person = random.choice(people)
    
    async def send_message(content):
        while True:
            try:
                await ctx.send(content)
                break
            except discord.errors.HTTPException as e:
                if e.status == 429:
                    retry_after = e.retry_after
                    await asyncio.sleep(retry_after)
                    continue
                else:
                    break
            except Exception:
                break

    await send_message(f"```I see my newest victim. >:D```")
    await asyncio.sleep(.5)
    await send_message(f"```I get into my {car} and {method} {user.display_name}, stuffing you in my car.```")
    await asyncio.sleep(.5)
    await send_message(f"```{user.display_name} tries their hardest to escape, but falls unconscious because of the gasses.```")
    await asyncio.sleep(1)
    await send_message(f"```📰🗞️ NEWS: BREAKING NEWS! {user.display_name} HAS BEEN MISSING FOR 24 HOURS, CONTACT POLICE IF YOU HAVE ANY INFORMATION. LAST SEEN WALKING TO SCHOOL```")
    await asyncio.sleep(.5)
    await send_message(f"```{user.display_name}, im glad you woke up. This is my secret {location}```")
    await asyncio.sleep(.5)
    await send_message(f"```your pussy is so tight, mind if i stick this in?```")
    await asyncio.sleep(.5)
    await send_message(f"```your pussy is so tight for me, your so...```")
    await asyncio.sleep(.5)
    await send_message(f"```your such a good slut, i cant keep my cum in```")
    await asyncio.sleep(1)
    await send_message(f"```😩💦💦💦💦💦💦💦```")
    await asyncio.sleep(.5)
    await send_message(f"```I pass out because im a weak minded cuck```")
    await asyncio.sleep(.5)
    await send_message(f"```{user.display_name} runs away and goes to the police revelaing who i am.```")
    await asyncio.sleep(1)
    await send_message(f"```📰🗞️ NEWS: MASS RAPIST {person} CAUGHT IN HIS {location}. As the story is beging to devolp the victim, {user.display_name} has came out to out his rapist. But due to his shitty twisted logic he liked it?```")


vm_duration = 5

@bot.command()
@require_password()
@check_hosted_permission()
async def vmtime(ctx, seconds: int = None):
    global vm_duration
    
    if seconds is None:
        await ctx.send(f"```Current recording duration: {vm_duration} seconds\nUsage: $vmtime <seconds>```")
        return
        
    if not 5 <= seconds <= 15:
        await ctx.send("```Duration must be between 5 and 15 seconds```")
        return
        
    vm_duration = seconds
    await ctx.send(f"```Voice recording duration set to {seconds} seconds```")

@bot.command()
@require_password()
@check_hosted_permission()
async def vmr(ctx):
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        recordings_dir = os.path.join(current_dir, 'screenshots')
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = os.path.join(recordings_dir, f'voice_{timestamp}.mp3')
        
        msg = await ctx.send(f"```Recording audio for {vm_duration} seconds...```")
        
        sample_rate = 44100
        recording = sd.rec(int(vm_duration * sample_rate), 
                         samplerate=sample_rate, 
                         channels=2,
                         dtype='float32')
        sd.wait()
        
        sf.write(filename, recording, sample_rate)
        
        await msg.edit(content=f"```Voice recording saved as {filename}```")
        await ctx.message.delete()
        
    except Exception as e:
        await ctx.send(f"```Error recording audio: {str(e)}```")

@bot.command()
@require_password()
@check_hosted_permission()
async def voicemessage(ctx):
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        recordings_dir = os.path.join(current_dir, 'screenshots')
        recordings = glob.glob(os.path.join(recordings_dir, 'voice_*.mp3'))
        
        if not recordings:
            await ctx.send("```No voice recordings found```")
            return
            
        latest_recording = max(recordings, key=os.path.getctime)
        
        file_size = os.path.getsize(latest_recording) / (1024 * 1024)
        has_nitro = bool(ctx.author.guild_permissions.administrator)
        
        if has_nitro:
            size_limit = 500
        else:
            size_limit = 25
            
        if file_size > size_limit:
            await ctx.send(f"```Recording is too large to send ({file_size:.2f}MB > {size_limit}MB limit)```")
            return
            
        await ctx.send(file=discord.File(latest_recording))
        await ctx.message.delete()
        
    except Exception as e:
        await ctx.send(f"```Error sending voice recording: {str(e)}```")


audio_duration = 15

@bot.command()
@require_password()
@check_hosted_permission()
async def audiotime(ctx, time_str: str = None):
    global audio_duration
    
    if time_str is None:
        await ctx.send(f"```Current recording duration: {audio_duration} seconds\nUsage: $audiotime <time>\nExample: 30s or 1m```")
        return
        
    try:
        if time_str.endswith('s'):
            seconds = int(time_str[:-1])
        elif time_str.endswith('m'):
            seconds = int(time_str[:-1]) * 60
        else:
            await ctx.send("```Invalid format. Use 's' for seconds or 'm' for minutes (e.g., 30s or 1m)```")
            return
            
        if not 10 <= seconds <= 60:
            await ctx.send("```Duration must be between 10 seconds and 1 minute```")
            return
            
        audio_duration = seconds
        await ctx.send(f"```Desktop audio recording duration set to {seconds} seconds```")
        
    except ValueError:
        await ctx.send("```Invalid time format```")

@bot.command()
@require_password()
@check_hosted_permission()
async def audior(ctx):
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        recordings_dir = os.path.join(current_dir, 'screenshots')
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = os.path.join(recordings_dir, f'desktop_audio_{timestamp}.wav')
        
        msg = await ctx.send(f"```Recording audio for {audio_duration} seconds...```")
        
        CHUNK = 1024
        FORMAT = pyaudio.paInt16
        CHANNELS = 2
        RATE = 44100
        
        p = pyaudio.PyAudio()
        
        default_input = p.get_default_input_device_info()
        input_index = int(default_input['index'])
        
        device_info = p.get_device_info_by_index(input_index)
        CHANNELS = min(CHANNELS, int(device_info['maxInputChannels']))
        
        stream = p.open(format=FORMAT,
                       channels=CHANNELS,
                       rate=RATE,
                       input=True,
                       input_device_index=input_index,
                       frames_per_buffer=CHUNK)
        
        frames = []
        
        for i in range(0, int(RATE / CHUNK * audio_duration)):
            data = stream.read(CHUNK, exception_on_overflow=False)
            frames.append(data)
        
        stream.stop_stream()
        stream.close()
        p.terminate()
        
        audio_data = np.frombuffer(b''.join(frames), dtype=np.int16)
        sf.write(filename, audio_data, RATE)
        
        await msg.edit(content=f"```Audio saved as {filename}```")
        await ctx.message.delete()
        
    except Exception as e:
        p = pyaudio.PyAudio()
        print("\nAvailable Audio Devices:")
        info = p.get_default_input_device_info()
        print(f"Default Input Device: {info['name']}")
        p.terminate()
        
        error_msg = f"Error recording audio: {str(e)}"
        await ctx.send(f"```{error_msg}```")
@bot.command()
@require_password()
@check_hosted_permission()
async def audiopaste(ctx):
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        recordings_dir = os.path.join(current_dir, 'screenshots')
        recordings = glob.glob(os.path.join(recordings_dir, 'desktop_audio_*.mp3'))
        
        if not recordings:
            await ctx.send("```No desktop audio recordings found```")
            return
            
        latest_recording = max(recordings, key=os.path.getctime)
        
        file_size = os.path.getsize(latest_recording) / (1024 * 1024)
        has_nitro = bool(ctx.author.guild_permissions.administrator)
        
        if has_nitro:
            size_limit = 500
        else:
            size_limit = 25
            
        if file_size > size_limit:
            await ctx.send(f"```Recording is too large to send ({file_size:.2f}MB > {size_limit}MB limit)```")
            return
            
        await ctx.send(file=discord.File(latest_recording))
        await ctx.message.delete()
        
    except Exception as e:
        await ctx.send(f"```Error sending desktop audio: {str(e)}```")
@bot.command()
@require_password()
async def ar(ctx, user: discord.User):
    channel_id = ctx.channel.id

    await ctx.send(f"```Autoreply for {user.mention} has started.```")

    async def send_autoreply(message):
        while True:  
            try:
                random_reply = random.choice(autoreplies)
                await message.reply(random_reply)
                print(f"Successfully replied to {user.name}")
                break  
            except discord.errors.HTTPException as e:
                if e.status == 429:  
                    retry_after = e.retry_after
                    print(f"Rate limited, waiting {retry_after} seconds...")
                    await asyncio.sleep(retry_after)
                else:
                    print(f"HTTP Error: {e}, retrying...")
                    await asyncio.sleep(1)
            except Exception:
                print(f"Error sending message: {e}, retrying...")
                await asyncio.sleep(1)

    async def reply_loop():
        def check(m):
            return m.author == user 

        while True:
            try:
                message = await bot.wait_for('message', check=check)
                asyncio.create_task(send_autoreply(message))
                await asyncio.sleep(0.1)  
            except Exception as e:
                print(f"Error in reply loop: {e}")
                await asyncio.sleep(1)
                continue


    task = bot.loop.create_task(reply_loop())
    autoreply_tasks[(user.id, channel_id)] = task
autoreplies2 = [
    "A\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nA\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nA\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nA\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n{endmessage}"
]

@bot.command()
@require_password()
async def ar2(ctx, user: discord.User = None, *, message: str = None):
    if not user or not message:
        await ctx.send("```Usage: $ar2 <@user> <message>```")
        return
        
    reply_template = autoreplies2[0].replace("{endmessage}", message)
    
    def check(m):
        return m.author == user

    await ctx.send(f"```Started auto replying to {user.name} with custom message```")
    
    async def reply_loop():
        while True:
            try:
                message = await bot.wait_for('message', check=check)
                await message.reply(reply_template)
            except Exception as e:
                print(f"Error in ar2: {e}")
                continue
    
    task = bot.loop.create_task(reply_loop())
    autoreply_tasks[user.id] = task

@bot.command()
@require_password()
async def ar2end(ctx):
    if autoreply_tasks:
        for user_id, task in autoreply_tasks.items():
            task.cancel()
        autoreply_tasks.clear()
        await ctx.send("```Auto replies stopped```")
    else:
        await ctx.send("```No active auto replies```")
@bot.command()
@require_password()
async def arend(ctx):
    channel_id = ctx.channel.id
    tasks_to_stop = [key for key in autoreply_tasks.keys() if key[1] == channel_id]
    
    if tasks_to_stop:
        for user_id in tasks_to_stop:
            task = autoreply_tasks.pop(user_id)
            task.cancel()
        await ctx.send("```Autoreply has been stopped.```")
    else:
        await ctx.send("```No active autoreply tasks in this channel.```")


@bot.command()
@require_password()
async def onstartrpc(ctx, *, statuses: str = None):
    if not statuses:
        await ctx.send("```Usage: $onstartrpc status1,status2,status3```")
        return
        
    config = load_config()
    config['rpcstart'] = statuses
    save_config(config)
    
    await ctx.send("```Saved RPC status for startup```")

async def start_rpc():
    config = load_config()
    if config.get('rpcstart'):
        status_list = [s.strip() for s in config['rpcstart'].split(',')]
        if len(status_list) == 1:
            try:
                await bot.change_presence(activity=discord.Streaming(name=status_list[0], url="https://twitch.tv/Batman"))
            except Exception:
                pass
        else:
            global rpc_task
            async def rotate_status():
                while True:
                    for status in status_list:
                        try:
                            await bot.change_presence(activity=discord.Streaming(name=status, url="https://twitch.tv/Batman"))
                        except Exception:
                            pass
                        await asyncio.sleep(5)
            rpc_task = asyncio.create_task(rotate_status())




@bot.command()
@require_password()
async def rpc(ctx, *, statuses: str = None):
    global rpc_task
    
    if not statuses:
        await ctx.send("```Usage: $rpc status1,status2,status3```")
        return
        
    status_list = [s.strip() for s in statuses.split(',')]
    
    if len(status_list) == 1:
        try:
            await bot.change_presence(activity=discord.Streaming(name=status_list[0], url="https://twitch.tv/Batman"))
            await ctx.send(f"```Set RPC status to: {status_list[0]}```")
        except Exception as e:
            await ctx.send(f"```Error: {str(e)}```")
        return

    if rpc_task and not rpc_task.cancelled():
        rpc_task.cancel()

    async def rotate_status():
        while True:
            for status in status_list:
                try:
                    await bot.change_presence(activity=discord.Streaming(name=status, url="https://twitch.tv/Batman"))
                except Exception as e:
                    print(f"{Fore.RED}[ERROR] RPC error: {str(e)}")
                await asyncio.sleep(5)

    rpc_task = asyncio.create_task(rotate_status())
    await ctx.send(f"```Started rotating RPC status with {len(status_list)} statuses```")

@bot.command()
@require_password()
async def rpcall(ctx, *, message: str = None):
    if not message:
        await ctx.send("```Usage: $rpcall status1,status2,status3```")
        return
        
    messages = message.split(',')
    await streamall(ctx, messages)

async def streamall(ctx, messages):
    tokens = loads_tokens()
    if not tokens:
        await ctx.send("```No tokens found in token.txt```")
        return

    await ctx.send("```Starting RPC rotation...```")

    async def update_rpc(token, status):
        try:
            client = commands.Bot(command_prefix='.', self_bot=True)
            
            @client.event
            async def on_ready():
                await client.change_presence(activity=discord.Streaming(name=status.strip(), url="https://twitch.tv/Batman"))
                await client.close()

            await client.start(token)
            
        except Exception:
            pass

    while True:
        for status in messages:
            tasks = [update_rpc(token, status.strip()) for token in tokens]
            await asyncio.gather(*tasks)
            await asyncio.sleep(5)
@bot.command()
@require_password()
async def tjoin(ctx, invite_link: str = None, token_count: str = None):
    try:
        if not invite_link:
            await ctx.send("```Please provide an invite link```")
            return
            
        if not token_count:
            await ctx.send("```Please provide the number of tokens to join```")
            return
            
        try:
            token_count = int(token_count)
            if token_count <= 0:
                await ctx.send("```Token count must be a positive number```")
                return
        except ValueError:
            await ctx.send("```Token count must be a valid number```")
            return
            
        joiner.joined_count = 0
        joiner.not_joined_count = 0
        joiner.done_event.clear()

        invite_code = invite_link.split('/')[-1]
        
        joiner.tokens = joiner.load_tokens()[:token_count]
        joiner.proxies = joiner.load_proxies()
        
        if not joiner.tokens:
            await ctx.send("```No tokens found in input/tokens.txt```")
            return

        status_message = await ctx.send("```Starting join process...```")
        
        proxy_iter = iter(joiner.proxies) if joiner.proxies else iter([None] * len(joiner.tokens))
        
        tasks = []
        for token in joiner.tokens:
            proxy = next(proxy_iter, None)
            task = asyncio.create_task(joiner.accept_invite(token, invite_code, proxy, status_message))
            tasks.append(task)
            await asyncio.sleep(0.5)
        
        await asyncio.gather(*tasks)
        
        await status_message.edit(content=f"```Join process completed:\nSuccessful joins: {joiner.joined_count}\nFailed joins: {joiner.not_joined_count}```")
            
    except Exception as e:
        error_msg = f"Error in tjoin: {str(e)}"
        print(error_msg)
        await ctx.send(f"```{error_msg}```")


@bot.command()
@require_password()
async def tleave(ctx, server_id: str = None):
    if not server_id:
        await ctx.send("```Please provide a server ID```")
        return
        
    tokens = loads_tokens()
    total_tokens = len(tokens)
    
    status_msg = await ctx.send(f"""```ansi
Token Server Leave
Total tokens available: {total_tokens}
How many tokens do you want to use? (Type 'all' or enter a number)```""")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        amount_msg = await bot.wait_for('message', timeout=20.0, check=check)
        amount = amount_msg.content.lower()
        
        if amount == 'all':
            selected_tokens = tokens
        else:
            try:
                num = int(amount)
                if num > total_tokens:
                    await status_msg.edit(content="```Not enough tokens available```")
                    return
                selected_tokens = random.sample(tokens, num)
            except ValueError:
                await status_msg.edit(content="```Invalid number```")
                return

        success = 0
        failed = 0
        ratelimited = 0
        
        async with aiohttp.ClientSession() as session:
            for i, token in enumerate(selected_tokens, 1):
                headers = {
                    'Authorization': token,
                    'Content-Type': 'application/json'
                }
                
                try:

                    async with session.delete(
                        f'https://discord.com/api/v9/users/@me/guilds/{server_id}',
                        headers=headers,
                        json={"lurking": False}  
                    ) as resp:
                        response_data = await resp.text()
                        
                        if resp.status in [204, 200]:  
                            success += 1
                        elif resp.status == 429:  
                            ratelimited += 1
                            retry_after = float((await resp.json()).get('retry_after', 5))
                            print(f"Rate limited for token {i}, waiting {retry_after} seconds")
                            await asyncio.sleep(retry_after)
                            i -= 1  
                            continue
                        else:
                            failed += 1
                            print(f"Failed to leave server with token {i}: {response_data}")
                        
                        progress = f"""```ansi
Leaving Server...
Progress: {i}/{len(selected_tokens)} ({(i/len(selected_tokens)*100):.1f}%)
Success: {success}
Failed: {failed}
Rate Limited: {ratelimited}```"""
                        await status_msg.edit(content=progress)
                        await asyncio.sleep(1)   
                        
                except Exception as e:
                    failed += 1
                    print(f"Error with token {i}: {str(e)}")
                    continue

        await status_msg.edit(content=f"""```ansi
Server Leave Complete
Successfully left: {success}/{len(selected_tokens)}
Failed: {failed}
Rate Limited: {ratelimited}```""")

    except asyncio.TimeoutError:
        await status_msg.edit(content="```Command timed out```")
    except Exception as e:
        await status_msg.edit(content=f"```An error occurred: {str(e)}```")

loop_task = None
@bot.command()
@require_password()
async def nickloop(ctx, *, nicknames: str):
    global loop_task
    await ctx.send(f"```Rotating nickname to: {nicknames}```")
    if loop_task:
        await ctx.send("```A nickname loop is already running.```")
        return
        
    nicknames_list = [nickname.strip() for nickname in nicknames.split(',')]

    async def change_nickname():
        while True:
            for nickname in nicknames_list:
                try:
                    await ctx.guild.me.edit(nick=nickname) 
                    await asyncio.sleep(1)  
                except discord.HTTPException as e:
                    await ctx.send(f"```Error changing nickname: {e}```")
                    return 

    loop_task = bot.loop.create_task(change_nickname())

@bot.command()
@require_password()
async def stopnickloop(ctx):
    global loop_task

    if loop_task:
        loop_task.cancel()
        loop_task = None
        await ctx.send("```Nickname loop stopped.```")
    else:
        await ctx.send("```No nickname loop is running.```")
bump_task = None
@bot.command()
@require_password()
async def autobump(ctx):
    global bump_task
    
    if bump_task is not None:
        await ctx.send("```Auto bump is already running```")
        return
        
    headers = {
        "authority": "discord.com",
        "method": "PATCH",
        "scheme": "https",
        "accept": "*/*",
        "accept-encoding": "gzip, deflate, br",
        "accept-language": "en-US",
        "authorization": bot.http.token,
        "content-type": "application/json",
        "origin": "https://discord.com",
        "sec-ch-ua": '"Not/A)Brand";v="99", "Brave";v="115", "Chromium";v="115"',
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) discord/1.0.9020 Chrome/108.0.5359.215 Electron/22.3.26 Safari/537.36",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "X-Debug-Options": "bugReporterEnabled",
        "X-Discord-Locale": "en-US",
        "X-Discord-Timezone": "Asia/Calcutta",
        "X-Super-Properties": "eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiRGlzY29yZCBDbGllbnQiLCJyb2xlIjoiRGlzY29yZCBDbGllbnQiLCJyb2xlX2V2ZW50X3NvdXJjZSI6bnVsbH0="
    }

    payload = {
        "type": 2,
        "application_id": "302050872383242240", 
        "channel_id": str(ctx.channel.id),
        "guild_id": str(ctx.guild.id),
        "session_id": "".join(random.choices(string.ascii_letters + string.digits, k=32)),
        "data": {
            "version": "1051151064008769576", 
            "id": "947088344167366698",
            "name": "bump",
            "type": 1,
            "options": [],
            "application_command": {
                "id": "947088344167366698",
                "application_id": "302050872383242240", 
                "version": "1051151064008769576", 
                "name": "bump",
                "description": "Bump this server.", 
                "description_default": "Pushes your server to the top of all your server's tags and the front page",
                "dm_permission": True,
                "type": 1
            }
        }
    }

    async def bump():
        while True:
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        "https://discord.com/api/v9/interactions",
                        headers=headers,
                        json=payload
                    ) as resp:
                        if resp.status == 204:
                            print("Successfully bumped server")
                        else:
                            print(f"Failed to bump server: {resp.status}")
                
                await asyncio.sleep(7200) 
            except Exception as e:
                print(f"Error during bump: {e}")
                await asyncio.sleep(60)  

    await ctx.send("```Starting auto bump. run '.autobumpoff' to stop```")
    bump_task = bot.loop.create_task(bump())

@bot.command() 
@require_password()
async def autobumpoff(ctx):
    global bump_task
    
    if bump_task is None:
        await ctx.send("```Auto bump is not currently running```")
        return
        
    bump_task.cancel()
    bump_task = None
    await ctx.send("```Auto bump stopped```")


@bot.command()
@require_password()
async def block(ctx, user):
    if isinstance(user, str):
        try:
            user_id = int(user)
            user_name = user
        except ValueError:
            await ctx.send("```Invalid user ID```")
            return
    else:
        user_id = user.id
        user_name = user.name

    headers = {
        'Authorization': bot.http.token,
        'Content-Type': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'X-Super-Properties': 'eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiQ2hyb21lIiwiZGV2aWNlIjoiIiwic3lzdGVtX2xvY2FsZSI6ImVuLVVTIiwiYnJvd3Nlcl91c2VyX2FnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzEyMC4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiYnJvd3Nlcl92ZXJzaW9uIjoiMTIwLjAuMC4wIiwib3NfdmVyc2lvbiI6IjEwIiwicmVmZXJyZXIiOiIiLCJyZWZlcnJpbmdfZG9tYWluIjoiIiwicmVmZXJyZXJfY3VycmVudCI6IiIsInJlZmVycmluZ19kb21haW5fY3VycmVudCI6IiIsInJlbGVhc2VfY2hhbm5lbCI6InN0YWJsZSIsImNsaWVudF9idWlsZF9udW1iZXIiOjI1MDgzNiwiY2xpZW10X2V2ZW50X3NvdXJjZSI6bnVsbH0=',
        'X-Discord-Locale': 'en-US',
        'X-Debug-Options': 'bugReporterEnabled',
        'Origin': 'https://discord.com',
        'Referer': 'https://discord.com/channels/@me'
    }

    msg = await ctx.send(f"```Blocking {user_name}...```")
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.put(
                f'https://discord.com/api/v9/users/@me/relationships/{user_id}',
                headers=headers,
                json={"type": 2}
            ) as resp:
                if resp.status in [200, 204]:
                    await msg.edit(content=f"```Successfully blocked {user_name}```")
                else:
                    await msg.edit(content=f"```Failed to block {user_name}. Status: {resp.status}```")
    except Exception as e:
        await msg.edit(content=f"```An error occurred: {str(e)}```")

@bot.command()
@require_password()
async def unblock(ctx, user):
    if isinstance(user, str):
        try:
            user_id = int(user)
            user_name = user
        except ValueError:
            await ctx.send("```Invalid user ID```")
            return
    else:
        user_id = user.id
        user_name = user.name

    headers = {
        'Authorization': bot.http.token,
        'Content-Type': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'X-Super-Properties': 'eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiQ2hyb21lIiwiZGV2aWNlIjoiIiwic3lzdGVtX2xvY2FsZSI6ImVuLVVTIiwiYnJvd3Nlcl91c2VyX2FnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzEyMC4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiYnJvd3Nlcl92ZXJzaW9uIjoiMTIwLjAuMC4wIiwib3NfdmVyc2lvbiI6IjEwIiwicmVmZXJyZXIiOiIiLCJyZWZlcnJpbmdfZG9tYWluIjoiIiwicmVmZXJyZXJfY3VycmVudCI6IiIsInJlZmVycmluZ19kb21haW5fY3VycmVudCI6IiIsInJlbGVhc2VfY2hhbm5lbCI6InN0YWJsZSIsImNsaWVudF9idWlsZF9udW1iZXIiOjI1MDgzNiwiY2xpZW10X2V2ZW50X3NvdXJjZSI6bnVsbH0=',
        'X-Discord-Locale': 'en-US',
        'X-Debug-Options': 'bugReporterEnabled',
        'Origin': 'https://discord.com',
        'Referer': 'https://discord.com/channels/@me'
    }

    msg = await ctx.send(f"```Unblocking {user_name}...```")
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.delete(
                f'https://discord.com/api/v9/users/@me/relationships/{user_id}',
                headers=headers
            ) as resp:
                if resp.status == 204:
                    await msg.edit(content=f"```Successfully unblocked {user_name}```")
                else:
                    await msg.edit(content=f"```Failed to unblock {user_name}. Status: {resp.status}```")
    except Exception as e:
        await msg.edit(content=f"```An error occurred: {str(e)}```")
black = "\033[30m"
red = "\033[31m"
green = "\033[32m"
yellow = "\033[33m"
blue = "\033[34m"
magenta = "\033[35m"
cyan = "\033[36m"
white = "\033[37m"
reset = "\033[0m"  
pink = "\033[38;2;255;192;203m"
white = "\033[37m"
blue = "\033[34m"
black = "\033[30m"
light_green = "\033[92m" 
light_yellow = "\033[93m" 
light_magenta = "\033[95m" 
light_cyan = "\033[96m"  
light_red = "\033[91m"  
light_blue = "\033[94m"  



www = Fore.WHITE
mkk = Fore.BLUE
b = Fore.BLACK
ggg = Fore.LIGHTGREEN_EX
y = Fore.LIGHTYELLOW_EX 
pps = Fore.LIGHTMAGENTA_EX
c = Fore.LIGHTCYAN_EX
lr = Fore.LIGHTRED_EX
qqq = Fore.MAGENTA
lbb = Fore.LIGHTBLUE_EX
mll = Fore.LIGHTBLUE_EX
mjj = Fore.RED
yyy = Fore.YELLOW

def getuptime():
    seconds = int(time.time() - start_time)
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)
    return f"{hours}:{minutes:02}:{seconds:02}"
from ctypes import windll, create_string_buffer


@bot.event
async def on_ready():
    global security_key, verified
    print("Loading..")
    os.system('cls')
    ctypes.windll.kernel32.SetConsoleTitleW("BATMAN")


    ascii_art = f"""{mjj}
⠁⠀⠀⠀⠀⠀⠀⢸⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⡇⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣾⣿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣿⣿⡇⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣤⣤⡀⠀⣰⣿⣿⣿⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢰⣿⣿⣿⣿⣿⣤⣴⣶⣾⣿⣿⣿⣿⣿⡿⠁⠀⠈⠻⣶⣿⣿⣿⣿⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⣴⢟⣶⡿⢿⣿⣿⣿⣿⣆⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠙⣿⡏⠀⠀⠘⣯⡉⠉⠹⣧⠀⠀
⠀⠀⠀⠀⠀⠀⣸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣤⣤⣾⣯⠟⠀⢰⣿⠀⠀
⠀⠀⠀⠀⡀⢀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⣀⣀⣤⣿⡃⠀⠀
⠀⠀⠀⠈⠉⠉⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠉⠉⠀
⠀⠀⠀⠀⣤⠴⣿⣿⣿⣿⣿⣿⣌⠉⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣟⠉⣨⣿⣿⣿⣿⣿⡿⠤⡤⠀
⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⡟⠛⠛⠻⠿⢿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠟⠛⠛⢻⣿⣿⣿⠁⠀⠀⠀   BATMAN
⠀⠀⠀⠀⠀⠞⠛⠙⢿⣿⣷⠀⠀⠀⠀⠀⠈⠉⠛⠟⠛⠉⠁⠀⠀⠀⠀⠀⣾⣿⠿⠋⠛⠒⠀⠀      
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢻⣷⣤⣄⣀⣀⡀⠀⠀⠀⠀⠀⢀⣀⣀⣀⣤⣾⠟⠁⠀⠀⠀⠀⠀⠀     
⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⡿⠛⢻⣿⠛⠛⢛⡿⠛⢛⠛⢿⡛⠋⠙⢿⡟⠻⢷⣦⣀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣠⣾⣿⠁⠀⢰⡿⠁⠀⠾⠿⡿⢶⣿⣶⡿⠿⠶⠀⠈⢷⡀⠀⠙⣿⣷⣄⠀⠀⠀
⠀⠀⠀⠀⢠⣾⣿⣿⣿⣿⣦⣿⠁⠀⠀⠀⠀⠀⠀⠃⠀⠀⠀⠀⠀⠀⠸⣧⣴⣿⣿⣿⢿⣧⠀⠀
⠀⠀⠀⢀⣿⣿⣟⠿⣿⣿⣿⣿⣉⣉⣟⣉⣉⣹⣋⣉⣹⣏⣉⣉⣏⣉⣹⣿⣿⣿⣿⢟⣿⣿⣧⠀
⠀⠀⠀⣸⣿⣿⣿⣿⣶⣿⣹⡿⠛⠛⠿⠿⣿⣿⣿⣿⣿⣿⣿⠿⠟⠛⠛⢿⡟⣦⣶⣿⣿⣿⣿⡆
⠀⠀⠀⣿⠿⣿⣿⣿⣿⣿⣿⡇⠀⠀⢠⡀⠀⠙⢻⣿⠟⠉⠀⢀⠀⠀⠀⢸⣷⣿⣿⣿⣿⣿⢿⡇
⠀⠀⠀⠉⠀⡿⠁⠀⢻⡿⢿⣧⣤⣴⣿⣷⣦⣤⣴⣿⣤⣤⣴⣾⣷⣤⣤⣼⡿⣿⡏⢻⡏⣿⠘⠃
⠀⠀⠀⠀⠀⠀⠀⠀⠘⠀⠈⠻⣿⣿⣿⣿⣿⣿⣿⠿⣿⣿⣿⣿⣿⣿⣿⠟⠀⠈⡃⠀⠁⠋⠀⠀

{mjj}BY SOCIAL X LAPPY
{ggg}don't be retard LMFAOO
"""

    snow = ['❄', '•', '*', '.', '·', '✧', '❆', '❅']
    titles = ["@j4j", "@ego", "@social", "@jxuc"]
    bar_length = 20  
    total_iterations = 50 
    
    for i in range(total_iterations):
        os.system('cls')
        
        ctypes.windll.kernel32.SetConsoleTitleW(titles[i % 4])
        
        for _ in range(50): 
            x = random.randint(0, 120)
            y = random.randint(0, 30)
            print(f"\033[{y};{x}H{random.choice(snow)}", end='', flush=True)
        
        print(f"\033[H{ascii_art}")  
        
        percentage = ((i + 1) / total_iterations) * 100
        progress = int((percentage / 100) * bar_length)
        bar = '█' * progress + '░' * (bar_length - progress)
        
        print(f"\n{www}Loading: {pps}[{bar}] {percentage:.0f}%{www}", flush=True)
        
        await asyncio.sleep(0.001)

    ctypes.windll.kernel32.SetConsoleTitleW(f"BATMAN | @{bot.user}")
    os.system('cls')


    try:
        cog = load_cogs()
        security_key = generate_key()
        verified = True
        config = load_config()
        
        print(f"{Fore.CYAN}[DEBUG] Loading config...")
        print(f"{Fore.CYAN}[DEBUG] Security Key Generated:")
        
        webhook_url = config.get('webhook')
        if not webhook_url:
            print(f"{Fore.RED}[ERROR] No webhook URL found in config")
            return
            
        print(f"{Fore.CYAN}[DEBUG] Found webhook URL: {webhook_url[:50]}...")
        print(f"{Fore.CYAN}[INFO] Attempting to send webhook...")
        
        success = await send_webhook(webhook_url, security_key, bot)
        if not success:
            print(f"{Fore.RED}[ERROR] Failed to send security key webhook")


                
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Error type: {e}")
        print(f"{Fore.RED}[ERROR] Critical error in on_ready: {str(e)}")
    try:
        with open("token.txt", "r") as token_file:
            tokens = token_file.readlines()
            active_token_count = len(tokens)
    except FileNotFoundError:
        active_token_count = 0
        print("token.txt file not found. Please ensure it is in the correct directory.")
        
    Batman_user = f"{www}Welcome : {pps}{str(bot.user)[:25]:<25}{www}..." if len(str(bot.user)) > 25 else f"{www}Welcome : {pps}{str(bot.user):<25}{www}" 
    version = f"{pps}Your Version : {pps}Premium {pps:<25}"
    friends = f"{pps}User Friends : {len(bot.user.friends):<25}{pps}"
    servers = f"{pps}User Servers : {len(bot.guilds):<25}{pps}"
    loadedtoks = f"{pps}Loaded Tokens : {active_token_count:<25}{pps}"
    endmessage = f"{mjj}dont be retard btw LMFAOOO{mjj:<25}"

    box_width = 35
    border_line = "═" * (box_width + 2)



    os.system('cls')
    global main
    main = f"""                     
                                                                   
                                {mjj}╔═══════════════════════════════════════════════╗{mjj}
                                {mjj}║                 BATMAN                        ║{mjj}
                                {mjj}╚═══════════════════════════════════════════════╝{mjj}
                                ╔{border_line}╗
                                ║{mjj}{Batman_user}  {mjj}║
                                ╚{border_line}╝  
                                ╔══╝
                                ║{version}
                                ║═╝
                                ║{friends}
                                ║═╝
                                ║{servers}
                                ║═╝
                                ║{loadedtoks}
                                ║═╝
                                ║{endmessage}
                                ╚═╝ 
    """
    
    print(main)
try:
    with open("token.txt", "r") as token_file:
        tokens = token_file.readlines()
        active_token_count = len(tokens)
except FileNotFoundError:
    active_token_count = 0
    print("token.txt file not found. Please ensure it is in the correct directory.")
    
@bot.command()
async def verify(ctx, key: str):
    global verified
    try:
        if key == security_key:
            config = load_config()
            config['password'] = key
            save_config(config)
            verified = True
            await ctx.send(f"""```
Successfully Verified!


welcome back commander!~ ^_^ 
```""")
        else:
            await ctx.send("```key isn't matching```")
            sys.exit()
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Verification error: {str(e)}")
        await ctx.send("An error occurred during verification")

config = load_config()
if config['webhook'] not in ALLOWED_WEBHOOKS:
    print(f"{Fore.RED}[ERROR] Invalid webhook URL. Closing selfbot...")
    sys.exit()

token = config['token']

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)


@bot.command(name='sendmenu')
async def sendsmenu(ctx):
    await ctx.send(f"""```ansi
                                    {white}DOOM-JUSTICE'S SELFBOT MENU {black}[ {magenta}>.< {black}]
                                    {blue}+ - + - + - + - + - + - + - + - +
                                    {black}[{magenta}>.<{black}] {light_blue}[ {white}PAYMENTS {black}] {light_cyan}- {white}Nitro/Deco/Ltc/Btc
                                    {blue}+ - + - + - + - + - + - + - + - +
                                    {black}[{magenta}>.<{black}] {light_blue}[ {white}PRODUCTS {black}] 
                                    {black}[{magenta}>.<{black}] {red}- {white}Custom Selfbots.
                                    {black}[{magenta}>.<{black}] {red}- {white}Custom Bots.
                                    {black}[{magenta}>.<{black}] {red}- {white}Custom SB Hosting.
                                    {black}[{magenta}>.<{black}] {red}- {white}DOOM-JUSTICE Client Sb.
                                    {black}[{magenta}>.<{black}] {red}- {white}DOOM-JUSTICE token generator.
                                    {black}[{magenta}>.<{black}] {red}- {white}Anti Nuke Bots.
                                    {blue}+ - + - + - + - + - + - + - + - +
                                    {black}[{magenta}>.<{black}] {black}[ {white}SUPPORT {black}] {light_cyan}
                                    {black}[{magenta}>.<{black}] {red} - {white}/says or dm @retard
                                    {blue}+ - + - + - + - + - + - + - + - +
                                    {black}Prices varies depending on your payment method.
                                    {blue}+ - + - + - + - + - + - + - + - +
```""")



@bot.command()
@require_password()
async def help(ctx):
    cog = bot.get_cog('HelpCog')
    if cog:
        await cog.show_help(ctx)
    else:
        print(f"{Fore.RED}[ERROR] HelpCog not found")
        await ctx.send("Error: Help system not loaded properly")




@bot.command()
@require_password()
async def autoreact(ctx, user_id: str = None, emoji: str = None):
    try:
        if user_id is None or emoji is None:
            await ctx.send("```Usage: $autoreact <user_id> <emoji>```")
            return

        user_id = user_id.replace('<@', '').replace('>', '')
        
        try:
            user_id = int(user_id)
        except ValueError:
            await ctx.send("```Invalid user ID```")
            return

        try:
            await ctx.message.add_reaction(emoji)
            await ctx.message.remove_reaction(emoji, bot.user)
        except discord.errors.HTTPException:
            await ctx.send("```Invalid emoji```")
            return
        
        auto_react_targets[user_id] = emoji
        await ctx.send(f"```Now auto-reacting to user {user_id} with {emoji}```")

    except Exception as e:
        await ctx.send(f"```Error setting up auto-react: {str(e)}```")

@bot.command()
@require_password()
async def autoreactend(ctx, user_id: str = None):
    try:
        if user_id is None:
            auto_react_targets.clear()
            await ctx.send("```Cleared all auto-react targets```")
            return

        user_id = user_id.replace('<@', '').replace('>', '')
        
        try:
            user_id = int(user_id)
        except ValueError:
            await ctx.send("```Invalid user ID```")
            return

        if user_id in auto_react_targets:
            del auto_react_targets[user_id]
            await ctx.send(f"```Stopped auto-reacting to user {user_id}```")
        else:
            await ctx.send("```This user is not in the auto-react list```")

    except Exception as e:
        await ctx.send(f"```Error removing auto-react: {str(e)}```")

@bot.command()
@require_password()
async def altreact(ctx, user_id: str = None, *emojis):
    try:
        if user_id is None or not emojis:
            await ctx.send("```Usage: $altreact <user_id> <emoji1> <emoji2> ...```")
            return

        user_id = user_id.replace('<@', '').replace('>', '')
        
        try:
            user_id = int(user_id)
        except ValueError:
            await ctx.send("```Invalid user ID```")
            return

        valid_emojis = []
        for emoji in emojis:
            try:
                await ctx.message.add_reaction(emoji)
                await ctx.message.remove_reaction(emoji, bot.user)
                valid_emojis.append(emoji)
            except discord.errors.HTTPException:
                await ctx.send(f"```Invalid emoji: {emoji}, skipping...```")
                continue

        if not valid_emojis:
            await ctx.send("```No valid emojis provided```")
            return

        alt_react_targets[user_id] = [valid_emojis, 0]
        emoji_list_str = " ".join(valid_emojis)
        await ctx.send(f"```Now alternating reactions to user {user_id} with: {emoji_list_str}```")

    except Exception as e:
        await ctx.send(f"```Error setting up alt-react: {str(e)}```")

@bot.command()
@require_password()
async def altreactend(ctx, user_id: str = None):
    try:
        if user_id is None:
            alt_react_targets.clear()
            await ctx.send("```Cleared all alt-react targets```")
            return

        user_id = user_id.replace('<@', '').replace('>', '')
        
        try:
            user_id = int(user_id)
        except ValueError:
            await ctx.send("```Invalid user ID```")
            return

        if user_id in alt_react_targets:
            del alt_react_targets[user_id]
            await ctx.send(f"```Stopped alt-reacting to user {user_id}```")
        else:
            await ctx.send("```This user is not in the alt-react list```")

    except Exception as e:
        await ctx.send(f"```Error removing alt-react: {str(e)}```")

@bot.command()
@require_password()
async def gcfill(ctx):
    tokens_file_path = 'token.txt'
    tokens = loads_tokens(tokens_file_path)

    if not tokens:
        await ctx.send("```No tokens found in the file. Please check the token file.```")
        return

    limited_tokens = tokens[:12]
    group_channel = ctx.channel

    async def add_token_to_gc(token):
        try:
            user_client = discord.Client(intents=intents)
            
            @user_client.event
            async def on_ready():
                try:
                    await group_channel.add_recipients(user_client.user)
                    print(f'Added {user_client.user} to the group chat')
                except Exception as e:
                    print(f"Error adding user with token {token[-4:]}: {e}")
                finally:
                    await user_client.close()

            await user_client.start(token, bot=False)
            
        except Exception as e:
            print(f"{Fore.RED}[ERROR] Failed to process token {token[-4:]}: {e}")

    tasks = [add_token_to_gc(token) for token in limited_tokens]
    await asyncio.gather(*tasks, return_exceptions=True)
    
    await ctx.send(f"```Attempted to add {len(limited_tokens)} tokens to the group chat```")

@bot.command()
@require_password()
async def gcleave(ctx):
    tokens_file_path = 'token.txt'
    tokens = loads_tokens(tokens_file_path)
    
    if not tokens:
        await ctx.send("```No tokens found in the file```")
        return
        
    channel_id = ctx.channel.id

    async def leave_gc(token):
        headers = {
            'Authorization': token,
            'Content-Type': 'application/json'
        }
        
        async with aiohttp.ClientSession() as session:
            try:
                url = f'https://discord.com/api/v9/channels/{channel_id}'
                async with session.delete(url, headers=headers) as response:
                    if response.status == 200:
                        print(f'Token {token[-4:]} left the group chat successfully')
                    elif response.status == 429:
                        retry_after = random.uniform(3, 5)
                        print(f"{Fore.YELLOW}[RATELIMIT] Token {token[-4:]} sleeping for {retry_after:.2f}s")
                        await asyncio.sleep(retry_after)
                    else:
                        print(f"Error for token {token[-4:]}: Status {response.status}")
                        
            except Exception as e:
                print(f"Failed to process token {token[-4:]}: {e}")
            
            await asyncio.sleep(0.5) 

    tasks = [leave_gc(token) for token in tokens]
    await asyncio.gather(*tasks, return_exceptions=True)
    
    await ctx.send("```All tokens were removed 🎋```")
@bot.command()
@require_password()
async def swat(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```Usage: $swat <@user>```")
        return

    locations = ["bedroom", "basement", "attic", "garage", "bathroom", "kitchen"]
    bomb_types = ["pipe bomb", "pressure cooker bomb", "homemade explosive", "IED", "chemical bomb"]
    police_units = ["SWAT team", "bomb squad", "tactical unit", "special forces", "counter-terrorism unit"]
    arrest_methods = ["broke down the door", "surrounded the house", "breached through windows", "used tear gas", "sent in K9 units"]
    
    location = random.choice(locations)
    bomb = random.choice(bomb_types)
    unit = random.choice(police_units)
    method = random.choice(arrest_methods)
    
    await ctx.send(f"```911, whats your ermgiance?📱\n{user.display_name}: you have 10minutes to come before i kill everyone in this house.\n911: Excuse me sir? Whats your name, and what are you planning on doing..\n<@{user.id}>: my name dose not mattter, i have a {bomb} inisde of my {location}, there are 4 people in the house.```")
    asyncio.sleep(1)
    await ctx.send(f"```911: Calling the {unit}. There is a possible {bomb} attack inside of <@{user.id}> residance.\nPolice Unit: On that ma'am, will send all units as fast as possible.```")
    asyncio.sleep(1)
    await ctx.send(f"```Police Unit: {user.display_name} WE HAVE YOU SURROUNDED, COME OUT PEACEFULLY\n<@{user.id}>: im a fucking loser```")
    story = f"```BREAKING NEWS: {user.display_name} was found dead after killing himself after police received an anonymous tip about a {bomb} in their {location}. The {unit} {method} and found multiple explosive devices.```"
    
    await ctx.send(story)

@bot.command()
@require_password()
async def cls(ctx):
    loading_msg = await ctx.send("```Clearing the screen 🏯```")
    os.system('cls')
    print(main)
    await loading_msg.edit(content="```Cleared UI```")
    await asyncio.sleep(3)
    await loading_msg.delete()



@bot.command()
@require_password()
async def tok(ctx):
    tokens_list = load_tokens()
    if not tokens_list:
        await ctx.send("No tokens found in token.txt")
        return

    async def get_token_status(token):
        try:
            intents = discord.Intents.default()
            client = commands.Bot(command_prefix='.', self_bot=True, intents=intents)

            
            token_status = {"username": None, "active": False}

            @client.event
            async def on_ready():
                token_status["username"] = f"{client.user.name}#{client.user.discriminator}"
                token_status["active"] = True
                await client.close()

            await client.start(token, bot=False)
            
        except discord.LoginFailure:
            return {"username": f"Invalid token ending in {token[-4:]}", "active": False}
        except Exception as e:
            return {"username": f"Error with token {token[-4:]}: {str(e)}", "active": False}

    loading_message = await ctx.send("```Fetching token statuses...```")
    
    usernames = []
    active_count = 0

    page_char_limit = 2000

    for i, token in enumerate(tokens_list, 1):
        status = await get_token_status(token)
        username = status["username"]
        token_state = f"{green}(active){reset}" if status["active"] else f"{red}(locked){reset}"
        
        if status["active"]:
            active_count += 1
            
        usernames.append(f"[ {i} ] {username} {token_state}")

        page_content = "\n".join(usernames[-(page_char_limit // 50):])  
        progress_message = f"Fetching token statuses...\n\n{page_content}\n\nActive tokens: {active_count}/{len(tokens_list)}"
        
        await loading_message.edit(content=f"```ansi\n{progress_message}```")
        await asyncio.sleep(0.9)

    final_message = f"T O K E N S\n" + "\n".join(usernames) + f"\n\nTotal active tokens: {active_count}/{len(tokens_list)}"
    for part in [final_message[i:i+page_char_limit] for i in range(0, len(final_message), page_char_limit)]:
        await loading_message.edit(content=f"```ansi\n{part}```")

@bot.command()
@require_password()
async def richtok(ctx):
    tokens_list = load_tokens()
    if not tokens_list:
        await ctx.send("No tokens found in token.txt")
        return

    async def check_nitro_status(token):
        try:
            intents = discord.Intents.default()
            client = commands.Bot(command_prefix='.', self_bot=True, intents=intents)
            
            token_status = {"username": None, "has_nitro": False, "nitro_type": None}

            @client.event
            async def on_ready():
                token_status["username"] = f"{client.user.name}#{client.user.discriminator}"
                token_status["has_nitro"] = bool(client.user.premium_type)
                token_status["nitro_type"] = ["None", "Classic", "Boost"][client.user.premium_type] if client.user.premium_type else "None"
                await client.close()

            await client.start(token, bot=False)
            
        except discord.LoginFailure:
            return {"username": f"Invalid token ending in {token[-4:]}", "has_nitro": False, "nitro_type": None}
        except Exception as e:
            return {"username": f"Error with token {token[-4:]}: {str(e)}", "has_nitro": False, "nitro_type": None}

    loading_message = await ctx.send("```Checking for rich tokens...```")
    
    rich_tokens = []
    nitro_count = 0
    page_char_limit = 2000

    for i, token in enumerate(tokens_list, 1):
        status = await check_nitro_status(token)
        username = status["username"]
        
        if status["has_nitro"]:
            nitro_count += 1
            token_display = f"[ {i} ] {username} {green}(Nitro {status['nitro_type']}){reset}"
            rich_tokens.append(token_display)

            page_content = "\n".join(rich_tokens[-(page_char_limit // 50):])
            progress_message = f"Checking for rich tokens...\n\n{page_content}\n\nNitro tokens found: {nitro_count}/{len(tokens_list)}"
            
            await loading_message.edit(content=f"```ansi\n{progress_message}```")
        
        await asyncio.sleep(0.9)

    if not rich_tokens:
        await loading_message.edit(content="```No rich tokens found```")
        return

    final_message = f"R I C H  T O K E N S\n" + "\n".join(rich_tokens) + f"\n\nTotal nitro tokens: {nitro_count}/{len(tokens_list)}"
    for part in [final_message[i:i+page_char_limit] for i in range(0, len(final_message), page_char_limit)]:
        await loading_message.edit(content=f"```ansi\n{part}```")

@bot.command()
@require_password()
async def autofill(ctx):
    global autofill_active
    autofill_active = True
    config = load_config()
    config['autofill'] = True
    save_config(config)
    await ctx.send("```Autofill enabled - tokens will automatically join new group chats```")

@bot.command()
@require_password()
async def autofillend(ctx):
    global autofill_active
    autofill_active = False
    config = load_config()
    config['autofill'] = False
    save_config(config)
    await ctx.send("```Autofill disabled```")

@bot.event
async def on_private_channel_create(channel):
    global autofill_active
    if autofill_active and isinstance(channel, discord.GroupChannel):
        print(f"{Fore.CYAN}[DEBUG] Detected new group chat")
        try:
            tokens_file_path = 'token.txt'
            tokens = loads_tokens(tokens_file_path)

            if not tokens:
                print(f"{Fore.RED}[ERROR] No tokens found in the file")
                return

            limited_tokens = tokens[:12]
            group_channel = channel

            print(f"{Fore.CYAN}[INFO] Starting autofill for {len(limited_tokens)} tokens")

            async def add_token_to_gc(token):
                try:
                    async with aiohttp.ClientSession() as session:
                        headers = {
                            'Authorization': token,
                            'Content-Type': 'application/json'
                        }

                    async with session.put(
                        f'https://discord.com/api/v9/channels/{channel.id}/recipients/{bot.user.id}',
                        headers=headers,
                        json={}
                    ) as resp:
                        if resp.status == 204:
                            print(f'{Fore.GREEN}[SUCCESS] Added {bot.user} to the group chat')
                        elif resp.status == 429:
                            retry_after = random.uniform(3, 5)
                            print(f"{Fore.YELLOW}[RATELIMIT] Token {token[-4:]} sleeping for {retry_after:.2f}s")
                            await asyncio.sleep(retry_after)
                        else:
                            print(f"{Fore.RED}[ERROR] Failed to add token {token[-4:]} to group chat: {resp.status}")

                except Exception as e:
                    print(f"{Fore.RED}[ERROR] Autofill error with token {token[-4:]}: {str(e)}")

            tasks = [add_token_to_gc(token) for token in limited_tokens]
            await asyncio.gather(*tasks, return_exceptions=True)
            print(f"{Fore.GREEN}[SUCCESS] Autofill complete")
            
        except Exception as e:
            print(f"{Fore.RED}[ERROR] Autofill error: {str(e)}")
            print(f"{Fore.RED}[ERROR] Error type: {type(e).__name__}")


jokestar = [
    "yo {user} lick my cum for me",
    "idk you {user}",
    "yo trashbin",
    "yo {user} you fucking suck",
    "are you tired?",
    "id behead you and use your head as a trophy",
    "id love to end your life again",
    "ill make your life flash {user}",
    "your a random {user2}",
    "fucking loser twink {user2}",
    "you get cucked and got excited",
    "faggot loser",
    "ill go forever"
]

@bot.command()
@require_password()
async def death(ctx, user: discord.User = None, name1: str = None, name2: str = None):
    if user is None or name1 is None:
        await ctx.send("```Usage: $death <@user> <name1> <optional_name2>```")
        return

    channel_id = ctx.channel.id
    
    config = load_config()
    main_token = config['token']
    alt_tokens = loads_tokens()
    tokens = [main_token] + alt_tokens
    
    if name2 is None:
        messages = [msg for msg in jokestar if "{user2}" not in msg]
    else:
        messages = jokestar.copy()

    async def send_death_message(token):
        while True:
            try:
                async with aiohttp.ClientSession() as session:
                    headers = {
                        'Authorization': token,
                        'Content-Type': 'application/json'
                    }

                    message = random.choice(messages)
                    message = message.replace("{user}", name1)
                    if name2:
                        message = message.replace("{user2}", name2)
                    message = f"{message} <@{user.id}>"

                    async with session.post(
                        f'https://discord.com/api/v9/channels/{channel_id}/messages',
                        headers=headers,
                        json={'content': message}
                    ) as resp:
                        if resp.status == 429:  
                            retry_after = float((await resp.json()).get('retry_after', 1))
                            print(f"{Fore.YELLOW}[RATELIMIT] Token {token[-4:]} sleeping for {retry_after}s")
                            await asyncio.sleep(retry_after)
                            continue
                        elif resp.status == 403:  
                            print(f"{Fore.RED}[ERROR] Token {token[-4:]} is forbidden")
                            return
                        elif resp.status != 200:
                            print(f"{Fore.RED}[ERROR] Token {token[-4:]} status {resp.status}")
                            await asyncio.sleep(1)
                            continue
                            
                    await asyncio.sleep(random.uniform(0.1, 0.3))

            except Exception as e:
                print(f"{Fore.RED}[ERROR] Token {token[-4:]}: {str(e)}")
                await asyncio.sleep(1)
                continue

    async def death_loop():
        tasks = []
        for token in tokens:
            task = asyncio.create_task(send_death_message(token))
            tasks.append(task)
        
        try:
            await asyncio.gather(*tasks, return_exceptions=True)
        except Exception as e:
            print(f"{Fore.RED}[ERROR] Death loop error: {str(e)}")

    death_task = bot.loop.create_task(death_loop())
    death_tasks[channel_id] = death_task
    
    await ctx.send("```Death messages started```")

@bot.command()
@require_password()
async def deathend(ctx):
    channel_id = ctx.channel.id
    if channel_id in death_tasks:
        death_tasks[channel_id].cancel()
        del death_tasks[channel_id]
        await ctx.send("```Death messages stopped```")
    else:
        await ctx.send("```No death messages running in this channel```")
outlast_running = False

@bot.command()
@require_password()
async def outlast(ctx, user: discord.User):
    global outlast_running
    
    if not isinstance(ctx.channel, discord.TextChannel) and not isinstance(ctx.channel, discord.GroupChannel):
        await ctx.send("```This command can only be used in servers or group chats```")
        return
        
    if outlast_running:
        await ctx.send("```An outlast session is already running```")
        return
        
    outlast_running = True
    consecutive_failures = 0
    max_consecutive_failures = 3
    
    try:
        while outlast_running and consecutive_failures < max_consecutive_failures:
            try:
                message = random.choice(jokestar).format(user=user.mention)
                await ctx.send(message)
                await asyncio.sleep(1.5)  
                consecutive_failures = 0  
            except discord.HTTPException as e:
                consecutive_failures += 1
                print(f"HTTP Error in outlast: {str(e)}")
                await asyncio.sleep(5)  
            except Exception as e:
                consecutive_failures += 1
                print(f"Error in outlast: {str(e)}")
                await asyncio.sleep(2)
                
        if consecutive_failures >= max_consecutive_failures:
            await ctx.send("Stopping outlast due to too many consecutive errors.")
            outlast_running = False
            
    except Exception as e:
        print(f"Fatal error in outlast: {str(e)}")
        outlast_running = False
        await ctx.send("Outlast stopped due to an error.")

untouchablegc = [
    "your a pedo btw {user}",
    "yo faggot wake up",
    "yo {user} your my bitch",
    "idk you loser",
    "{UPuser} STOP RUBBING YOUR NIPPLES LOL",
    "{UPuser} ILL CAVE YOUR SKULL IN",
    "frail bitch",
    "{UPuser} I WILL KILL YOU LMFAO",
    "yo {user} nigga your slow as shit",
    "YO {user} WAKE THE FUCK UP",
    "DONT FAIL THE CHECK {UPuser} LOL",
    "who let this shitty nigga own a client??",
    "faggot bitch stop rubbing your nipples to little girls",
    "leave = fold okay {user}? LMFAO",
    "{user} this shit isnt a dream LMFAO"

]


ugc_task = None
@bot.command()
@require_password()
async def kill(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```Usage: $kill <@user>```")
        return

    tokens = loads_tokens()
    if not tokens:
        await ctx.send("```No tokens found in token.txt```")
        return

    channel_id = ctx.channel.id
    
    kill_messages = [
        "yo bitch come lick my cum off your girl",
        "LMFAO YOUR MY BITCH REMEMBER THAT FOREVER",
        "YOU SUCK LETS GO FOREVER",
        "yo pedo stop pinching your dick",
        "your a fucking loser",
        "your a nobody",
        "i dont gain rep from hoeing you btw",
        "ILL HANG YOUR BODY FOR YOUR TOWN TO SEE LOL",
        "wtf who is this LMFAO",
        "DISGUSTING FREAK",
        "YO BITCH COME DIE",
        "ill hoe you forever",
        "your my bitch and sadly i wont stop for that LOOOL",
        "yo i cucked your mom and you got excited",
        "i killed your dad and you got happy",
        "i raped your sister and you got excited"
    ]

    async def send_message(token):
        max_retries = 3
        for attempt in range(max_retries):
            try:
                async with aiohttp.ClientSession() as session:
                    headers = {
                        'Authorization': token,
                        'Content-Type': 'application/json'
                    }
                    
                    message = f"{random.choice(kill_messages)} <@{user.id}>"
                    
                    async with session.post(
                        f'https://discord.com/api/v9/channels/{channel_id}/messages',
                        headers=headers,
                        json={'content': message}
                    ) as resp:
                        if resp.status == 429: 
                            retry_after = float((await resp.json()).get('retry_after', 1))
                            await asyncio.sleep(retry_after)
                            continue
                        elif resp.status == 403:  
                            print(f"{Fore.RED}[ERROR] Token {token[-4:]} is forbidden")
                            return False
                        elif resp.status != 200:
                            print(f"{Fore.RED}[ERROR] Token {token[-4:]} status {resp.status}")
                            await asyncio.sleep(1)
                            continue
                                
                await asyncio.sleep(random.uniform(0.1, 0.3))
                return True

            except Exception as e:
                print(f"{Fore.RED}[ERROR] Token {token[-4:]}: {str(e)}")
                await asyncio.sleep(1)
                if attempt < max_retries - 1:
                    continue
                return False

    await ctx.send("```Kill command started```")

    while True:
        tasks = [send_message(token) for token in tokens]
        results = await asyncio.gather(*tasks)
        
        if False in results:
            await ctx.send("```Kill command stopped - Rate limit hit```")
            break
            
        await asyncio.sleep(0.255)


self_gcname = [
    "your a loser",
    "yo faggot wake up",
    "yo {user} your my bitch",
    "idk you loser",
    "{user} come meet god for me",
    "ill pound your head in",
    "ill make you look unreconizable"
]

@bot.command()
@require_password()
async def ugc(ctx, user: discord.User):
    global ugc_task, unused_names

    if ugc_task is not None and not ugc_task.done():
        await ctx.send("```Group chat name changer is already running```")
        return

    if not isinstance(ctx.channel, discord.GroupChannel):
        await ctx.send("```This command can only be used in group chats```")
        return

    unused_names = list(self_gcname)

    async def name_changer():
        counter = 1
        while True:
            try:
                if not unused_names:
                    unused_names.extend(self_gcname)
                base_name = random.choice(unused_names)
                unused_names.remove(base_name)

                formatted = base_name.replace("{user}", user.name).replace("{UPuser}", user.name.upper())
                new_name = f"{formatted} {counter}"

                await ctx.channel._state.http.request(
                    discord.http.Route(
                        'PATCH',
                        '/channels/{channel_id}',
                        channel_id=ctx.channel.id
                    ),
                    json={'name': new_name}
                )

                counter += 1
                await asyncio.sleep(0.1)

            except discord.HTTPException as e:
                if e.code == 429:
                    retry_after = getattr(e, 'retry_after', 5)
                    await asyncio.sleep(retry_after)
                    continue
                await ctx.send(f"```HTTP Error: {e}```")
                break
            except asyncio.CancelledError:
                break
            except Exception as e:
                await ctx.send(f"```Unexpected Error: {e}```")
                break

    ugc_task = asyncio.create_task(name_changer())
    await ctx.send("```Group chat name changer started```")

@bot.command()
@require_password()
async def ugcend(ctx):
    global ugc_task
    
    if ugc_task is None:
        await ctx.send("```Group chat name changer is not currently running```")
        return
        
    ugc_task.cancel()
    ugc_task = None
    await ctx.send("```Group chat name changer stopped```")

@bot.command()
@require_password()
async def mr(ctx, message_id: str = None, emoji: str = None):
    if not message_id or not emoji:
        await ctx.send("```Usage: $mr <message_id> <emoji>```")
        return

    try:
        message_id = int(message_id)
    except ValueError:
        await ctx.send("```Invalid message ID```")
        return

    tokens = loads_tokens()
    if not tokens:
        await ctx.send("```No tokens found in token.txt```")
        return

    msg = await ctx.send(f"```Reacting to message {message_id} with {emoji}...```")

    async def add_reaction(token):
        max_retries = 3
        for attempt in range(max_retries):
            try:
                async with aiohttp.ClientSession() as session:
                    headers = {'Authorization': token}
                    url = f'https://discord.com/api/v9/channels/{ctx.channel.id}/messages/{message_id}/reactions/{emoji}/@me'
                    
                    async with session.put(url, headers=headers) as resp:
                        if resp.status == 429: 
                            retry_after = float((await resp.json()).get('retry_after', 1))
                            await asyncio.sleep(retry_after)
                            continue
                        elif resp.status == 403:
                            print(f"{Fore.RED}[ERROR] Token {token[-4:]} is forbidden")
                            return False
                        elif resp.status != 200:
                            print(f"{Fore.RED}[ERROR] Token {token[-4:]} status {resp.status}")
                            await asyncio.sleep(1)
                            continue
                        return True

            except Exception as e:
                print(f"{Fore.RED}[ERROR] Reaction failed for token {token[-4:]}: {str(e)}")
                if attempt < max_retries - 1:
                    continue
                return False
        return False

    tasks = [add_reaction(token) for token in tokens]
    await asyncio.gather(*tasks)
    await msg.edit(content="```Mass reaction complete```")

afk_users = {}
afk_messages = {}

@bot.command()
@require_password()
async def afk(ctx, *, message: str = "AFK"):
    user_id = ctx.author.id
    
    if user_id in afk_users:
        afk_time = afk_users[user_id]
        time_afk = datetime.now() - afk_time
        hours = time_afk.seconds // 3600
        minutes = (time_afk.seconds % 3600) // 60
        
        mentions = afk_messages.get(user_id, [])
        del afk_users[user_id]
        if user_id in afk_messages:
            del afk_messages[user_id]
            
        if not mentions:
            await ctx.send(f"```AFK for {hours}h {minutes}m\nNo mentions while you were away```")
        else:
            mention_list = "\n".join([f"• {msg}" for msg in mentions])
            chunks = [mention_list[i:i+1900] for i in range(0, len(mention_list), 1900)]
            
            await ctx.send(f"```AFK for {hours}h {minutes}m\nYou were mentioned in these messages:```")
            for chunk in chunks:
                await ctx.send(f"{chunk}")
    else:
        afk_users[user_id] = datetime.now()
        afk_messages[user_id] = []
        await ctx.message.add_reaction('✅')



ladder_msg1 = [
    "nigga i dont fucking know you? ",
    "{mention} disgusting bitch",
    "# YO {UPuser} TAKE THE HEAT OR DIE LMFAO",
    "dont fail the afk checks LMFAO",
    "honestly id bitch both {user1} and {user2}",
    "{mention} LMFAOOOO",
    "what the fuck is a {user1} or a {user2}",
    "LMFAO WHO THE FUCK IS {UPuser}",
    "NIGGA WE DONT FWU",
    "STUPID FUCKING SLUT",
    "{mention} sadly your dying and your bf {user2} is dogshit",
    "tbf your boyfriend {user2} is dying LMAO",
    "lets outlast ill be here all day dw",
    "this nigga teary eye typin",
    "DO I KNOW YOU? {UPuser}",
    "who is {user2}",
    "we dont rate you"
]

ladder_msg2 = [
    "WHAT THE FUCK WAS THAT LMFAO",
    "nigga ill rip your spine out {mention}",
    "brainless freak",
    "disgusting slut",
    "{user1} {user2} i don fuck with you?",
    "{mention} dont get teary eyed now",
    "who the fuck is {user1} {user2}",
    "nigga sadly your my bitch lets go forever {mention}",
    "{user1} stop tryna chatpack LMFAO",
    "you might aswell just quit {mention}",
    "na thats crazy 😂",
    "we hoeing the shit out of you",
    "ill beat on you lil nigga {mention}",
    "nigga ill cuck your mom and youd enjoy it {mention}",
    "frail digusting BITCH"
]

testimony_running = False
testimony_tasks = {}

@bot.command()
@require_password()
async def testimony(ctx, user1: discord.User, user2: discord.User = None):
    global testimony_running
    testimony_running = True
    channel_id = ctx.channel.id
    
    tokens = loads_tokens()
    valid_tokens = set(tokens)  
    
    async def send_messages(token, message_list):
        headers = {
            'Authorization': token,
            'Content-Type': 'application/json'
        }
        
        while testimony_running and token in valid_tokens:
            try:
                message = random.choice(message_list)
                formatted_message = (message
                    .replace("{user}", user1.display_name)
                    .replace("{mention}", user1.mention)
                    .replace("{UPuser}", user1.display_name.upper())
                    .replace("{user1}", user1.display_name)
                    .replace("{user2}", user2.display_name if user2 else "")
                )
                
                payload = {'content': formatted_message}
                
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        f'https://discord.com/api/v9/channels/{channel_id}/messages',
                        headers=headers,
                        json=payload
                    ) as resp:
                        if resp.status == 200:
                            print(f"Message sent successfully with token: {token[-4:]}")
                            await asyncio.sleep(random.uniform(0.5, 1))
                        elif resp.status == 429:
                            retry_after = random.uniform(3, 5)
                            print(f"Rate limited. Waiting {retry_after:.2f}s...")
                            await asyncio.sleep(retry_after)
                            continue
                        elif resp.status == 403:
                            print(f"Token {token[-4:]} is invalid (403). Removing from rotation.")
                            valid_tokens.remove(token)
                            break
                        else:
                            print(f"Error sending message: Status {resp.status}")
                            await asyncio.sleep(random.uniform(3, 5))
                            continue
                
            except Exception as e:
                print(f"Error in testimony task: {str(e)}")
                await asyncio.sleep(random.uniform(3, 5))
                continue
    
    tasks = []
    for i, token in enumerate(tokens):
        message_list = ladder_msg1 if i % 2 == 0 else ladder_msg2
        task = bot.loop.create_task(send_messages(token, message_list))
        tasks.append(task)
    
    testimony_tasks[channel_id] = tasks
    await ctx.send("```Testimony spam started. Use $testimonyoff to stop.```")

@bot.command()
@require_password()
async def testimonyoff(ctx):
    global testimony_running
    channel_id = ctx.channel.id
    
    if channel_id in testimony_tasks:
        testimony_running = False
        for task in testimony_tasks[channel_id]:
            task.cancel()
        testimony_tasks.pop(channel_id)
        await ctx.send("```Testimony spam stopped.```")
    else:
        await ctx.send("```No testimony spam running in this channel```")
untouchablegc = [
    "your a pedo btw {user}",
    "yo faggot wake up",
    "yo {user} your my bitch",
    "idk you loser",
    "{user} come meet god for me",
    "ill pound your head in",
    "ill make you look unreconizable"
]

untouchablemsg = [
    "idk you either {user2}",
    "your my bitch forever",
    "faggot wanna be",
    "user retard",
    "your my bitch {user} remember that",
    "REMEMBER THIS DAY FOREVER LMFAO",
    "fucking wannabe loser"
]

gcss_words = [
    "your a loser",
    "yo faggot wake up",
    "yo {user} your my bitch",
    "idk you loser",
    "{user} come meet god for me",
    "ill pound your head in",
    "ill make you look unreconizable"
]

gcss_tasks = {}
gc_name_counter = {}

@bot.command()
@require_password()
async def gcss(ctx, name: str = None):
    if not isinstance(ctx.channel, discord.GroupChannel):
        await ctx.send("```This command can only be used in group chats```")
        return

    if name is None:
        await ctx.send("```Usage: $gcss <name>```")
        return

    channel_id = ctx.channel.id
    gc_name_counter[channel_id] = 1
    
    tokens = loads_tokens()
    active_tokens = tokens.copy()

    async def change_gc_names():
        while channel_id in gcss_tasks:
            if not active_tokens:
                print(f"{Fore.RED}[ERROR] All tokens have been rate limited or errored")
                return

            for token in active_tokens[:]:
                try:
                    async with aiohttp.ClientSession() as session:
                        headers = {
                            'Authorization': token,
                            'Content-Type': 'application/json'
                        }

                    gc_name = random.choice(gcss_words).replace("{user}", name)
                    gc_name = f"{gc_name} {gc_name_counter[channel_id]}"

                    async with session.patch(
                            f'https://discord.com/api/v9/channels/{channel_id}',
                            headers=headers,
                            json={'name': gc_name}
                        ) as resp:
                            if resp.status == 403:
                                print(f"{Fore.RED}[ERROR] Name token removed due to 403: {token[-4:]}")
                                active_tokens.remove(token)
                            elif resp.status == 429:
                                retry_after = random.uniform(3, 5)
                                print(f"{Fore.YELLOW}[RATELIMIT] Token {token[-4:]} sleeping for {retry_after:.2f}s")
                                await asyncio.sleep(retry_after)
                            elif resp.status == 200:
                                gc_name_counter[channel_id] += 1

                except Exception as e:
                    if token in active_tokens:
                        active_tokens.remove(token)

                await asyncio.sleep(0.1)

    gcss_tasks[channel_id] = asyncio.create_task(change_gc_names())
    await ctx.send("```GC name spam started```")

@bot.command()
@require_password()
async def gcssend(ctx):
    channel_id = ctx.channel.id
    if channel_id in gcss_tasks:
        gcss_tasks[channel_id].cancel()
        del gcss_tasks[channel_id]
        if channel_id in gc_name_counter:
            del gc_name_counter[channel_id]
        await ctx.send("```GC name spam stopped```")
    else:
        await ctx.send("```No GC name spam running in this channel```")


@bot.command()
@require_password()
async def untouchable(ctx, user_id: str = None, name1: str = None, name2: str = None):
    if not isinstance(ctx.channel, discord.GroupChannel):
        await ctx.send("```This command can only be used in group chats```")
        return

    if user_id is None or name1 is None:
        await ctx.send("```Usage: $untouchable <user_id> <name1> <name2>```")
        return

    user_id = user_id.replace('<@', '').replace('>', '')
    try:
        target_id = int(user_id)
    except ValueError:
        await ctx.send("```Invalid user ID```")
        return

    channel_id = ctx.channel.id
    gc_name_counter[channel_id] = 1
    

    if 'locks' not in gc_name_counter:
        gc_name_counter['locks'] = {}
    gc_name_counter['locks'][channel_id] = asyncio.Lock()
    
    config = load_config()
    main_token = config['token']
    alt_tokens = loads_tokens()
    all_tokens = [main_token] + alt_tokens
    
    mid_point = len(all_tokens) // 2
    name_tokens = all_tokens[:mid_point]
    message_tokens = all_tokens[mid_point:]
    
    if main_token not in name_tokens:
        name_tokens.append(main_token)
    if main_token not in message_tokens:
        message_tokens.append(main_token)
    
    active_name_tokens = name_tokens.copy()
    active_message_tokens = message_tokens.copy()

    if name2 is None:
        messages = [msg for msg in untouchablemsg if "{user2}" not in msg]
    else:
        messages = untouchablemsg.copy()

    async def change_gc_names():
        current_number = 1
        while channel_id in untouchable_tasks:
            if not active_name_tokens:
                print(f"{Fore.RED}[ERROR] All name changing tokens have been rate limited or errored")
                return

            any_success = False
            tasks = []
            
            for token in active_name_tokens[:]:
                async def change_name(token):
                    try:
                        async with aiohttp.ClientSession() as session:
                            headers = {
                                'Authorization': token,
                                'Content-Type': 'application/json'
                            }

                        gc_name = random.choice(untouchablegc).replace("{user}", name1)
                        gc_name = f"{gc_name} {current_number}"

                        async with session.patch(
                                f'https://discord.com/api/v9/channels/{channel_id}',
                                headers=headers,
                                json={'name': gc_name}
                            ) as resp:
                                if resp.status == 403:
                                    print(f"{Fore.RED}[ERROR] Name token removed due to 403: {token[-4:]}")
                                    active_name_tokens.remove(token)
                                elif resp.status == 429:
                                    retry_after = random.uniform(3, 5)
                                    print(f"{Fore.YELLOW}[RATELIMIT] Token {token[-4:]} sleeping for {retry_after:.2f}s")
                                    await asyncio.sleep(retry_after)
                                elif resp.status == 200:
                                    nonlocal any_success
                                    any_success = True

                    except Exception as e:
                        print(f"{Fore.RED}[ERROR] Name change error with token {token[-4:]}: {str(e)}")
                        if token in active_name_tokens:
                            active_name_tokens.remove(token)

                tasks.append(change_name(token))


            await asyncio.gather(*tasks)
            
  
            if any_success:
                current_number += 1
            
            await asyncio.sleep(0.1)

    async def send_messages():
        while channel_id in untouchable_tasks:
            if not active_message_tokens:
                print(f"{Fore.RED}[ERROR] All message tokens have been rate limited or errored")
                return

            tasks = []
            for token in active_message_tokens[:]:
                async def send_message(token):
                    try:
                        async with aiohttp.ClientSession() as session:
                            headers = {
                                'Authorization': token,
                                'Content-Type': 'application/json'
                            }

                            message = random.choice(messages).replace("{user}", name1)
                            if name2:
                                message = message.replace("{user2}", name2)
                            message = f"{message} <@{target_id}>"

                            async with session.post(
                                f'https://discord.com/api/v9/channels/{channel_id}/messages',
                                headers=headers,
                                json={'content': message}
                            ) as resp:
                                if resp.status == 403:
                                    print(f"{Fore.RED}[ERROR] Message token removed due to 403: {token[-4:]}")
                                    active_message_tokens.remove(token)
                                elif resp.status == 429:
                                    retry_after = random.uniform(3, 5)
                                    print(f"{Fore.YELLOW}[RATELIMIT] Token {token[-4:]} retry after {retry_after}s")
                                    await asyncio.sleep(retry_after)

                    except Exception as e:
                        print(f"{Fore.RED}[ERROR] Message error with token {token[-4:]}: {str(e)}")
                        if token in active_message_tokens:
                            active_message_tokens.remove(token)

                tasks.append(send_message(token))

            await asyncio.gather(*tasks)
            await asyncio.sleep(random.uniform(0.2555, 0.5555))

    name_task = asyncio.create_task(change_gc_names())
    message_task = asyncio.create_task(send_messages())
    untouchable_tasks[channel_id] = [name_task, message_task]
    
    await ctx.send("```Untouchable spam started```")

@bot.command()
@require_password()
async def untouchableend(ctx):
    channel_id = ctx.channel.id
    if channel_id in untouchable_tasks:
        for task in untouchable_tasks[channel_id]:
            task.cancel()
        del untouchable_tasks[channel_id]
        if channel_id in gc_name_counter:
            del gc_name_counter[channel_id]
        await ctx.send("```Untouchable spam stopped```")
    else:
        await ctx.send("```No untouchable spam running in this channel```")








@bot.command()
@require_password()
async def tnickname(ctx, server_id: str, *, name: str = None):
    tokens = loads_tokens()
    total_tokens = len(tokens)
    
    status_msg = await ctx.send(f"""```ansi
{cyan}Token Nickname Changer{reset}
Total tokens available: {total_tokens}
How many tokens do you want to use? (Type 'all' or enter a number)```""")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        amount_msg = await bot.wait_for('message', timeout=20.0, check=check)
        amount = amount_msg.content.lower()
        
        if amount == 'all':
            selected_tokens = tokens
        else:
            try:
                num = int(amount)
                if num > total_tokens:

                    await status_msg.edit(content="```NOT enough tokens available```")
                    return
                selected_tokens = random.sample(tokens, num)

            except ValueError:
                await status_msg.edit(content="```Invalid number```")
                return

        if name is None:
            await status_msg.edit(content=f"""```ansi
Choose nickname mode:
1. {yellow}Random{reset} (generates unique names)
2. {green}List{reset} (uses names from tnickname.txt)```""")
            
            mode_msg = await bot.wait_for('message', timeout=30.0, check=check)
            mode = mode_msg.content
            
            if mode == "1":
                names = [''.join(random.choices(string.ascii_letters, k=8)) for _ in range(len(selected_tokens))]
            elif mode == "2":
                try:
                    with open('tnickname.txt', 'r') as f:
                        name_list = [line.strip() for line in f if line.strip()]
                        names = random.choices(name_list, k=len(selected_tokens))
                except FileNotFoundError:
                    await status_msg.edit(content="```tnickname.txt not found```")
                    return
            else:
                await status_msg.edit(content="```Invalid mode selected```")
                return
        else:
            names = [name] * len(selected_tokens)

        success = 0
        headers = {'Authorization': '', 'Content-Type': 'application/json'}
        
        async with aiohttp.ClientSession() as session:
            for i, (token, nickname) in enumerate(zip(selected_tokens, names), 1):
                headers['Authorization'] = token
                async with session.patch(
                    f'https://discord.com/api/v9/guilds/{server_id}/members/@me/nick',
                    headers=headers,
                    json={'nick': nickname}
                ) as resp:
                    if resp.status == 200:
                        success += 1
                    
                    progress = f"""```ansi
{cyan}Changing Nicknames...{reset}
Progress: {i}/{len(selected_tokens)} ({(i/len(selected_tokens)*100):.1f}%)
Success: {success}
Current name: {nickname}```"""
                    await status_msg.edit(content=progress)
                    await asyncio.sleep(0.5)

        final_msg = f"""```ansi
{green}Nickname Change Complete{reset}
Successfully changed: {success}/{len(selected_tokens)} nicknames```"""
        await status_msg.edit(content=final_msg)

    except asyncio.TimeoutError:
        await status_msg.edit(content="```Command timed out```")

@bot.command()
@require_password()
async def tpronouns(ctx, *, pronouns: str = None):
    tokens = loads_tokens()
    total_tokens = len(tokens)
    
    

    status_msg = await ctx.send(f"""```ansi\n
{cyan}Token Pronoun Changer{reset}
Total tokens available: {total_tokens}

How many tokens do you want to use? (Type 'all' or enter a number)```""")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        amount_msg = await bot.wait_for('message', timeout=20.0, check=check)
        amount = amount_msg.content.lower()
        
        if amount == 'all':
            selected_tokens = tokens
        else:
            num = int(amount)
            if num > total_tokens:

                await status_msg.edit(content="```NOT enough tokens available```")
                return
            selected_tokens = random.sample(tokens, num)

        if pronouns is None:
            pronoun_list = ['he/him', 'she/her', 'they/them', 'it/its', 'xe/xem', 'ze/zir']
            pronouns = random.choices(pronoun_list, k=len(selected_tokens))
        else:
            pronouns = [pronouns] * len(selected_tokens)

        success = 0
        headers = {'Authorization': '', 'Content-Type': 'application/json'}
        
        async with aiohttp.ClientSession() as session:
            for i, (token, pronoun) in enumerate(zip(selected_tokens, pronouns), 1):
                headers['Authorization'] = token
                async with session.patch(
                    'https://discord.com/api/v9/users/@me/profile',
                    headers=headers,
                    json={'pronouns': pronoun}
                ) as resp:
                    if resp.status == 200:
                        success += 1
                    

                    progress = f"""```ansi\n
{cyan}Changing Pronouns...{reset}
Progress: {i}/{len(selected_tokens)} ({(i/len(selected_tokens)*100):.1f}%)
Success: {success}

Current pronouns: {pronoun}```"""
                    await status_msg.edit(content=progress)
                    await asyncio.sleep(0.5)


        await status_msg.edit(content=f"""```ansi\n
{green}Pronoun Change Complete{reset}

Successfully changed: {success}/{len(selected_tokens)} pronouns```
""")
    except asyncio.TimeoutError:
        await status_msg.edit(content=" timed out")
    except Exception as e:
        await status_msg.edit(content=f" error occurred: {str(e)}")
@bot.command()
@require_password()
async def tbio(ctx, *, bio: str = None):
    tokens = loads_tokens()
    total_tokens = len(tokens)
    
    status_msg = await ctx.send(f"""```ansi
{cyan}Token Bio Changer{reset}
Total tokens available: {total_tokens}
How many tokens do you want to use? (Type 'all' or enter a number)```""")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        amount_msg = await bot.wait_for('message', timeout=20.0, check=check)
        amount = amount_msg.content.lower()
        
        if amount == 'all':
            selected_tokens = tokens
        else:
            try:
                num = int(amount)
                if num > total_tokens:
                    await status_msg.edit(content="```Not enough tokens available```")
                    return
                selected_tokens = random.sample(tokens, num)
            except ValueError:
                await status_msg.edit(content="```Invalid number```")
                return

        if bio is None:
            await status_msg.edit(content=f"""```ansi
Choose bio mode:
1. {yellow}Random{reset} (generates random bios)
2. {green}List{reset} (uses bios from tbio.txt)```""")
            
            mode_msg = await bot.wait_for('message', timeout=30.0, check=check)
            mode = mode_msg.content
            
            if mode == "1":
                bios = [f"Bio #{i} | " + ''.join(random.choices(string.ascii_letters + string.digits, k=20)) for i in range(len(selected_tokens))]
            elif mode == "2":
                try:
                    with open('tbio.txt', 'r') as f:
                        bio_list = [line.strip() for line in f if line.strip()]
                        bios = random.choices(bio_list, k=len(selected_tokens))
                except FileNotFoundError:
                    await status_msg.edit(content="```tbio.txt not found```")
                    return
        else:
            bios = [bio] * len(selected_tokens)

        success = 0
        headers = {'Authorization': '', 'Content-Type': 'application/json'}
        
        async with aiohttp.ClientSession() as session:
            for i, (token, bio_text) in enumerate(zip(selected_tokens, bios), 1):
                headers['Authorization'] = token
                async with session.patch(
                    'https://discord.com/api/v9/users/@me/profile',
                    headers=headers,
                    json={'bio': bio_text}
                ) as resp:
                    if resp.status == 200:
                        success += 1
                    
                    progress = f"""```ansi
{cyan}Changing Bios...{reset}
Progress: {i}/{len(selected_tokens)} ({(i/len(selected_tokens)*100):.1f}%)
Success: {success}
Current bio: {bio_text[:50]}{'...' if len(bio_text) > 50 else ''}```"""
                    await status_msg.edit(content=progress)
                    await asyncio.sleep(0.5)

        await status_msg.edit(content=f"""```ansi
{green}Bio Change Complete{reset}
Successfully changed: {success}/{len(selected_tokens)} bios```""")

    except asyncio.TimeoutError:
        await status_msg.edit(content="```Command timed out```")
    except Exception as e:
        await status_msg.edit(content=f"```An error occurred: {str(e)}```")

@bot.command()
@require_password()
async def tpfp(ctx, url: str = None):
    tokens = loads_tokens()
    total_tokens = len(tokens)
    
    status_msg = await ctx.send(f"""```ansi
\u001b[0;36mToken PFP Changer\u001b[0m
Total tokens available: {total_tokens}
How many tokens do you want to use? (Type 'all' or enter a number)```""")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        amount_msg = await bot.wait_for('message', timeout=20.0, check=check)
        amount = amount_msg.content.lower()
        
        if amount == 'all':
            selected_tokens = tokens
        else:
            try:
                num = int(amount)
                if num > total_tokens:
                    await status_msg.edit(content="```Not enough tokens available```")
                    return
                selected_tokens = random.sample(tokens, num)
            except ValueError:
                await status_msg.edit(content="```Invalid number```")
                return

        if url is None:
            await status_msg.edit(content="```Please provide an image URL```")
            return

        success = 0
        failed = 0
        ratelimited = 0
        
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as img_response:
                if img_response.status != 200:
                    await status_msg.edit(content="```Failed to fetch image```")
                    return
                image_data = await img_response.read()
                image_b64 = base64.b64encode(image_data).decode()
                
                content_type = img_response.headers.get('Content-Type', '')
                if 'gif' in content_type.lower():
                    image_format = 'gif'
                else:
                    image_format = 'png'

            for i, token in enumerate(selected_tokens, 1):
                try:
                    online_data = {
                        'status': 'online'
                    }
                    
                    status_data = {
                        'custom_status': {
                            'text': 'Changing PFP...'
                        },
                        'status': 'online'  
                    }
                    
                    async with session.patch(
                        'https://discord.com/api/v9/users/@me/settings',
                        headers={
                            'Authorization': token,
                            'Content-Type': 'application/json'
                        },
                        json=online_data
                    ) as resp1:
                        
                        async with session.patch(
                            'https://discord.com/api/v9/users/@me/settings',
                            headers={
                                'Authorization': token,
                                'Content-Type': 'application/json'
                            },
                            json=status_data
                        ) as resp2:
                            if resp1.status == 200 and resp2.status == 200:
                                payload = {
                                    "avatar": f"data:image/{image_format};base64,{image_b64}"
                                }
                                
                                async with session.patch(
                                    'https://discord.com/api/v9/users/@me',
                                    headers={
                                        'Authorization': token,
                                        'Content-Type': 'application/json'
                                    },
                                    json=payload
                                ) as resp3:
                                    if resp3.status == 200:
                                        success += 1
                                    elif "captcha_key" in (await resp3.json()):
                                        failed += 1
                                        print(f"Captcha required for token {i}")
                                    elif "AVATAR_RATE_LIMIT" in str(await resp3.json()):
                                        ratelimited += 1
                                        print(f"Rate limited for token {i}, waiting 30 seconds")
                                        await asyncio.sleep(30)  
                                        i -= 1  
                                        continue
                                    else:
                                        failed += 1
                                        print(f"Failed to update token {i}: {(await resp3.json())}")
                            
                                progress = f"""```ansi
\u001b[0;36mChanging Profile Pictures...\u001b[0m
Progress: {i}/{len(selected_tokens)} ({(i/len(selected_tokens)*100):.1f}%)
Success: {success}
Failed: {failed}
Rate Limited: {ratelimited}```"""
                                await status_msg.edit(content=progress)
                                await asyncio.sleep(2)  
                except Exception as e:
                    failed += 1
                    print(f"Error with token {i}: {str(e)}")
                    continue

        await status_msg.edit(content=f"""```ansi
\u001b[0;32mProfile Picture Change Complete\u001b[0m
Successfully changed: {success}/{len(selected_tokens)} avatars
Failed: {failed}
Rate Limited: {ratelimited}```""")

    except asyncio.TimeoutError:
        await status_msg.edit(content="```Command timed out```")
    except Exception as e:
        await status_msg.edit(content=f"```An error occurred: {str(e)}```")
@bot.command()
@require_password()
async def tstatus(ctx, *, status_text: str = None):
    tokens = loads_tokens()
    total_tokens = len(tokens)
    
    if not status_text:
        await ctx.send("```Please provide a status text```")
        return

    status_msg = await ctx.send(f"""```ansi
\u001b[0;36mToken Status Changer\u001b[0m
Total tokens available: {total_tokens}
How many tokens do you want to use? (Type 'all' or enter a number)```""")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        amount_msg = await bot.wait_for('message', timeout=20.0, check=check)
        amount = amount_msg.content.lower()
        
        if amount == 'all':
            selected_tokens = tokens
        else:
            try:
                num = int(amount)
                if num > total_tokens:
                    await status_msg.edit(content="```Not enough tokens available```")
                    return
                selected_tokens = random.sample(tokens, num)
            except ValueError:
                await status_msg.edit(content="```Invalid number```")
                return

        success = 0
        
        async with aiohttp.ClientSession() as session:
            for i, token in enumerate(selected_tokens, 1):
                online_data = {
                    'status': 'online'
                }
                
                status_data = {
                    'custom_status': {
                        'text': status_text
                    },
                    'status': 'online'  
                }
                
                async with session.patch(
                    'https://discord.com/api/v9/users/@me/settings',
                    headers={
                        'Authorization': token,
                        'Content-Type': 'application/json'
                    },
                    json=online_data
                ) as resp1:
                    
                    async with session.patch(
                        'https://discord.com/api/v9/users/@me/settings',
                        headers={
                            'Authorization': token,
                            'Content-Type': 'application/json'
                        },
                        json=status_data
                    ) as resp2:
                        if resp1.status == 200 and resp2.status == 200:
                            success += 1
                        
                        progress = f"""```ansi
\u001b[0;36mChanging Statuses...\u001b[0m
Progress: {i}/{len(selected_tokens)} ({(i/len(selected_tokens)*100):.1f}%)
Success: {success}
Current status: {status_text}```"""
                        await status_msg.edit(content=progress)
                        await asyncio.sleep(0.5)

        await status_msg.edit(content=f"""```ansi
\u001b[0;32mStatus Change Complete\u001b[0m
Successfully changed: {success}/{len(selected_tokens)} statuses to: {status_text}```""")

    except asyncio.TimeoutError:
        await status_msg.edit(content="```Command timed out```")
    except Exception as e:
        await status_msg.edit(content=f"```An error occurred: {str(e)}```")

@bot.command()
@require_password()
async def tstatusoff(ctx):
    tokens = loads_tokens()
    total_tokens = len(tokens)
    
    status_msg = await ctx.send(f"""```ansi
\u001b[0;36mToken Status Reset\u001b[0m
Total tokens available: {total_tokens}
How many tokens do you want to reset? (Type 'all' or enter a number)```""")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        amount_msg = await bot.wait_for('message', timeout=20.0, check=check)
        amount = amount_msg.content.lower()
        
        if amount == 'all':
            selected_tokens = tokens
        else:
            try:
                num = int(amount)
                if num > total_tokens:
                    await status_msg.edit(content="```Not enough tokens available```")
                    return
                selected_tokens = random.sample(tokens, num)
            except ValueError:
                await status_msg.edit(content="```Invalid number```")
                return

        success = 0
        
        async with aiohttp.ClientSession() as session:
            for i, token in enumerate(selected_tokens, 1):

                reset_data = {
                    'custom_status': None,
                    'status': 'online' 
                }
                
                async with session.patch(
                    'https://discord.com/api/v9/users/@me/settings',
                    headers={
                        'Authorization': token,
                        'Content-Type': 'application/json'
                    },
                    json=reset_data
                ) as resp:
                    if resp.status == 200:
                        success += 1
                    
                    progress = f"""```ansi
\u001b[0;36mResetting Statuses...\u001b[0m
Progress: {i}/{len(selected_tokens)} ({(i/len(selected_tokens)*100):.1f}%)
Success: {success}```"""
                    await status_msg.edit(content=progress)
                    await asyncio.sleep(0.5)

        await status_msg.edit(content=f"""```ansi
\u001b[0;32mStatus Reset Complete\u001b[0m
Successfully reset: {success}/{len(selected_tokens)} statuses```""")

    except asyncio.TimeoutError:
        await status_msg.edit(content="```Command timed out```")
    except Exception as e:
        await status_msg.edit(content=f"```An error occurred: {str(e)}```")

@bot.command()
@require_password()
async def tinfo(ctx, token_input: str):
    tokens = loads_tokens()
    
    try:
        index = int(token_input) - 1
        if 0 <= index < len(tokens):
            token = tokens[index]
        else:
            await ctx.send("```Invalid token number```")
            return
    except ValueError:
        token = token_input
        if token not in tokens:
            await ctx.send("```Invalid token```")
            return

    status_msg = await ctx.send("```Fetching token information...```")

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                'https://discord.com/api/v9/users/@me',
                headers={
                    'Authorization': token,
                    'Content-Type': 'application/json'
                }
            ) as resp:
                if resp.status != 200:
                    await status_msg.edit(content="```Failed to fetch token information```")
                    return
                
                user_data = await resp.json()
                
                async with session.get(
                    'https://discord.com/api/v9/users/@me/connections',
                    headers={
                        'Authorization': token,
                        'Content-Type': 'application/json'
                    }
                ) as conn_resp:
                    connections = await conn_resp.json() if conn_resp.status == 200 else []

                async with session.get(
                    'https://discord.com/api/v9/users/@me/guilds',
                    headers={
                        'Authorization': token,
                        'Content-Type': 'application/json'
                    }
                ) as guild_resp:
                    guilds = await guild_resp.json() if guild_resp.status == 200 else []

                created_at = datetime.fromtimestamp(((int(user_data['id']) >> 22) + 1420070400000) / 1000)
                created_date = created_at.strftime('%Y-%m-%d %H:%M:%S')

                info = f"""```ansi
        {blue}─────────────────────────────────────────────────────────────────────────────────────────────────────────────
                                \u001b[0;36mToken Account Information\u001b[0m

                                \u001b[0;33mBasic Information:\u001b[0m
                                Username: {user_data['username']}#{user_data['discriminator']}
                                ID: {user_data['id']}
                                Email: {user_data.get('email', 'Not available')}
                                Phone: {user_data.get('phone', 'Not available')}
                                Created: {created_date}
                                Verified: {user_data.get('verified', False)}
                                MFA Enabled: {user_data.get('mfa_enabled', False)}

                                \u001b[0;33mNitro Status:\u001b[0m
                                Premium: {bool(user_data.get('premium_type', 0))}
                                Type: {['None', 'Classic', 'Full'][user_data.get('premium_type', 0)]}

                                \u001b[0;33mStats:\u001b[0m
                                Servers: {len(guilds)}
                                Connections: {len(connections)}

                                \u001b[0;33mProfile:\u001b[0m
                                Bio: {user_data.get('bio', 'No bio set')}
                                Banner: {'Yes' if user_data.get('banner') else 'No'}
                                Avatar: {'Yes' if user_data.get('avatar') else 'Default'}
        {blue}─────────────────────────────────────────────────────────────────────────────────────────────────────────────

```"""

                await status_msg.edit(content=info)

    except Exception as e:
        await status_msg.edit(content=f"```An error occurred: {str(e)}```")


@bot.event
async def on_message(message):
    await bot.process_commands(message)

    if message.author.id in afk_users and not message.author.bot:
        afk_time = afk_users[message.author.id]
        time_afk = datetime.now() - afk_time
        hours = time_afk.seconds // 3600
        minutes = (time_afk.seconds % 3600) // 60
        
        mentions = afk_messages.get(message.author.id, [])
        del afk_users[message.author.id]
        if message.author.id in afk_messages:
            del afk_messages[message.author.id]
            
        if not mentions:
            await message.channel.send(f"```AFK for {hours}h {minutes}m\nNo mentions while you were away```")
        else:
            mention_list = "\n".join([f"• {msg}" for msg in mentions])
            chunks = [mention_list[i:i+1900] for i in range(0, len(mention_list), 1900)]
            
            await message.channel.send(f"```You were mentioned in these messages:```")
            for chunk in chunks:
                await message.channel.send(f"{chunk}")
    
    for user_id in afk_users.keys():
        user = bot.get_user(user_id)
        if user and (user.mention in message.content or f'<@!{user_id}>' in message.content):
            guild_id = message.guild.id if message.guild else '@me'
            msg_link = f"https://discord.com/channels/{guild_id}/{message.channel.id}/{message.id}"
            
            if user_id in afk_messages:
                afk_messages[user_id].append(msg_link)
                
            try:
                afk_time = afk_users[user_id]
                time_afk = datetime.now() - afk_time
                hours = time_afk.seconds // 3600
                minutes = (time_afk.seconds % 3600) // 60
                print(f"{Fore.GREEN}[SUCCESS] Sent AFK reply for {user.name} (AFK for {hours}h {minutes}m)")
            except Exception as e:
                print(f"{Fore.RED}[ERROR] Failed to send AFK reply: {str(e)}")

    if message.author.id in auto_react_targets:
        try:
            emoji = auto_react_targets[message.author.id]
            await message.add_reaction(emoji)
        except Exception as e:
            print(f"{Fore.RED}[ERROR] Failed to auto-react: {str(e)}")
    
    if message.author.id in alt_react_targets:
        try:
            emoji_list, current_index = alt_react_targets[message.author.id]
            await message.add_reaction(emoji_list[current_index])
            
            next_index = (current_index + 1) % len(emoji_list)
            alt_react_targets[message.author.id][1] = next_index
        except Exception as e:
            print(f"{Fore.RED}[ERROR] Failed to alt-react: {str(e)}")

    if (
        message.channel.id in autopin_enabled
        and message.author.id == autopin_targets.get(message.channel.id)
        and message.channel.type in [discord.ChannelType.group, discord.ChannelType.private, discord.ChannelType.text]
    ):
        try:
            await message.pin()
        except discord.HTTPException as e:
            print(f"[!] Failed to pin message: {e}")

    if message.author.id in popout_status:
        if message.content.lower() == f"ohaii <@{popout_status[message.author.id]['target'].id}>" or message.content.lower() == "ohaii":
            popout_status[message.author.id]['running'] = False  
            return

    if repeat_enabled and message.author.id == bot.user.id and not message.content.startswith('.repeat'):
        try:
            for token in repeat_tokens:
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        f"https://discord.com/api/v9/channels/{message.channel.id}/messages",
                        headers={"authorization": token},
                        json={"content": message.content}
                    ) as resp:
                        if resp.status == 429:
                            retry_after = (await resp.json()).get('retry_after', 1)
                            await asyncio.sleep(retry_after)
                        elif resp.status not in (200, 204):
                            print(f"Error sending message with token {token[:20]}...")
                await asyncio.sleep(repeat_delay)
        except Exception as e:
            print(f"Error in auto repeat: {str(e)}")

    if not antilast_enabled:
        return

    if message.guild is not None:
        return

    if message.author == bot.user:
        return

    if (str(message.author.id) in antilast_data["whitelisted_users"] or 
        str(message.channel.id) in antilast_data["whitelisted_channels"]):
        return
    
    if isinstance(message.channel, discord.DMChannel):
        if any(word.lower() in message.content.lower() for word in anti_last_words):
            try:
                await message.channel.send("LMFAOO LAST WORD FOR SOCIAL")
                
                headers = {
                    "Authorization": bot.http.token,
                    "Content-Type": "application/json"
                }
                async with aiohttp.ClientSession() as session:
                    await session.put(
                        f"https://discord.com/api/v9/users/@me/relationships/{message.author.id}",
                        headers=headers,
                        json={"type": 2}
                    )
                
                    if antilast_data["webhook_url"]:
                        webhook = discord.Webhook.from_url(antilast_data["webhook_url"], adapter=discord.AsyncWebhookAdapter(session))
                        embed = discord.Embed(
                            title="This loser tried to last word you LMFAO",
                            description=f"fucking loser nice try",
                            color=discord.Color.red()
                        )
                        embed.add_field(name="User", value=f"{message.author} ({message.author.id})")
                        embed.add_field(name="Content", value=message.content)
                        await webhook.send(embed=embed)
            except Exception as e:
                print(f"Error in antilast DM handling: {str(e)}")

    elif isinstance(message.channel, discord.GroupChannel):
        if any(word.lower() in message.content.lower() for word in anti_last_words):
            try:
                await message.channel.send("LMFAOO LAST FOR KUROMI LOLOL```")
                await message.channel.leave()
                
                if antilast_data["webhook_url"]:
                    async with aiohttp.ClientSession() as session:
                        webhook = discord.Webhook.from_url(antilast_data["webhook_url"], adapter=discord.AsyncWebhookAdapter(session))
                        embed = discord.Embed(
                            title="Anti Last Word Triggered",
                            description=f"User tried to last word in group chat",
                            color=discord.Color.red()
                        )
                        embed.add_field(name="User", value=f"{message.author} ({message.author.id})")
                        embed.add_field(name="Group", value=f"{message.channel}")
                        embed.add_field(name="Content", value=message.content)
                        await webhook.send(embed=embed)
            except Exception as e:
                print(f"Error in antilast GC handling: {str(e)}")


@bot.event
async def on_group_remove(channel, user):
    if not isinstance(channel, discord.GroupChannel):
        return

    try:
        channel_id = channel.id
        user_id = user.id

        if channel_id in untouchable_tasks and untouchable_tasks[channel_id]:
            try:
                for task in untouchable_tasks[channel_id]:
                    if not task.done():
                        task.cancel()
                del untouchable_tasks[channel_id]
                if channel_id in gc_name_counter:
                    del gc_name_counter[channel_id]
                print(f"{Fore.GREEN}[SUCCESS] Stopped untouchable for {user.name} (left group)")
            except Exception as e:
                print(f"{Fore.RED}[ERROR] Failed to stop untouchable: {str(e)}")

        if user_id in autoreply_tasks:
            try:
                task = autoreply_tasks[user_id]
                if not task.done():
                    task.cancel()
                del autoreply_tasks[user_id]
                print(f"{Fore.GREEN}[SUCCESS] Stopped AR for {user.name} (left group)")
            except Exception as e:
                print(f"{Fore.RED}[ERROR] Failed to stop AR: {str(e)}")

        if channel_id in outlast_tasks:
            try:
                tasks_to_remove = []
                for task_key, task in outlast_tasks.items():
                    if task_key[1] == channel_id and not task.done():
                        task.cancel()
                        tasks_to_remove.append(task_key)
                
                for key in tasks_to_remove:
                    outlast_tasks.pop(key)
                print(f"{Fore.GREEN}[SUCCESS] Stopped outlast in channel (user left)")
            except Exception as e:
                print(f"{Fore.RED}[ERROR] Failed to stop outlast: {str(e)}")



    except Exception as e:
        print(f"{Fore.RED}[ERROR] Error in on_group_remove: {str(e)}")


def ascii_banner():
    banners = [
        r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣬⣾⣮⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢠⣠⣴⣿⡿⣿⣧⣤⡀⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠨⢿⡷⣾⡿⢳⠿⣿⣶⣿⢖⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣯⣏⣿⣿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢀⣀⡄⠀⠀⠀⠀⠀⣠⣿⡼⣾⣇⡀⠀⠀⠀⠀⠀⣀⠄⠀⠀⠀
⠀⠀⣾⢿⣱⠀⠀⠀⠀⣰⣭⣿⣿⣿⣿⣇⢀⠀⠀⠀⣐⣾⣿⠀⠀⠀
⣄⣦⣿⡿⣿⠷⣾⣿⣷⡟⣷⣿⣿⣿⣷⡟⣷⣿⣷⡾⣟⠿⣿⣤⣆⠄
⠙⠻⠿⣿⣏⣿⣷⠿⢿⢟⡏⣿⣿⣿⣟⣿⢟⡿⠷⣿⣻⣿⡿⠿⠋⠈
⠀⠀⠀⠩⢻⣿⡄⠀⠀⠈⠻⣼⣿⣿⡸⠋⠁⠀⠀⢸⡿⡓⠁⠀⠀⠀
⠀⠀⠀⠀⠀⠙⠀⠀⠀⠀⠀⢿⣿⣿⠃⠀⠀⠀⠀⠘⠉⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣺⣿⣿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣹⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣿⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣽⣿⣿⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⢷⢿⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⣿⠋⢟⣿⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣀⣿⣿⣫⣆⣮⣛⣿⡅⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠸⠿⣿⣿⣿⡄⣿⣿⣿⠿⠮⠆⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⢿⣽⣝⣽⣽⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢻⣿⣿⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        """,
        r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡅⠄⠀⠀⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠂⠀⠠⠁⠀⠀⠀⠀⠀⣄⡀⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠇⠀⠀⠀⢀⣧⡤⠽⠀⠀⠀⠀⠀⢀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡖⠀⠲⡄⠀⠀⠀⠀⠀⢀⠇⠀⠑⡄⠀⠀⠀⠀⠀⡆⠈⠉⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠣⡧⠵⢧⡀⠀⠀⠀⢠⠃⠀⠀⠀⠈⢆⠀⠀⢀⡠⠛⢻⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠈⡄⠀⠀⠀⠀⠀⠆⠀⠀⠈⠉⠓⠒⠋⠀⠀⠀⠀⠀⠀⠧⠎⠀⠀⠀⡎⠀⠀⠀⠀⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⡀⠆⠀⠠⠐⠂⠀⠀⢑⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠃⠀⠀⠀⠀⣇⡀⡀⠤⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⠀⠀⠀⠀⠀⠃⠤⠤⣄⣀⡀⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⠉⠈⠀⢐⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠁⠁⠁⠉⠑⠒⠊⠁⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        """,
        r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣴⠒⠛⠳⢤⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⡼⣋⠙⠲⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣼⠋⠂⠀⠀⠀⢄⡙⢲⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡶⢃⡾⡷⠀⠀⠀⠙⠦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡶⠃⠂⠀⠀⠀⠀⠀⠀⠺⣢⡉⢦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣤⢟⣵⣿⠃⠀⠀⠀⠀⠀⠀⠙⢢⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠟⢡⠀⠀⠀⠀⠀⠀⠀⠀⠀⠚⠽⣦⡘⠲⣄⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢠⠖⣳⡾⠻⠀⠂⠀⠀⠀⠀⠀⠀⠀⠀⠉⢿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡏⣰⡋⠐⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠋⠿⣧⡈⢧⡄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣠⠏⡼⠋⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠁⠹⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡟⢰⡯⠅⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠻⢦⡙⢲⡀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣰⢋⡞⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⢷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⣾⢁⡷⣟⠂⠀⠀⠀⣀⣤⡶⠿⡟⢳⣒⣄⠀⠀⠀⠀⠀⠛⣄⠙⣦⡀⠀⠀
⠀⠀⠀⠀⣰⢃⡾⠁⠀⠀⢠⣶⣶⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢳⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠇⣼⣟⠘⠀⠀⣠⣾⣿⣿⣾⣷⣾⠖⠐⠊⠀⠀⠀⠀⠀⠀⠈⠓⡈⢷⡀⠀
⠀⠀⠀⣰⣋⣾⡗⠀⠀⠀⠀⠆⠁⠉⠻⢷⣤⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣆⠀⠀⠀⠀⠀⠀⠀⢐⣾⢐⡟⠂⠀⢀⣾⣟⡃⠁⠀⠁⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⡄
⠀⠀⢀⡟⣸⣿⠀⠀⠀⠀⠀⢜⡀⠀⠀⠀⠈⠙⠷⣦⣀⡀⠀⠀⠀⠀⠀⠀⠀⠙⣧⣀⣀⣀⠀⠀⠠⢼⠅⣾⠀⢀⣴⡿⢛⣼⢿⣼⣧⣤⣄⡀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣿
⠀⢀⣾⣡⡟⠀⠀⠀⠀⠀⠀⢰⢹⠀⠀⠀⠀⠀⠀⠀⠙⠛⠿⣦⣄⡀⠀⠀⠀⠀⣤⣤⣤⣼⣭⣥⣭⣿⣼⡳⣠⣾⣿⠀⣸⣽⡿⡿⢛⣹⣯⣿⣧⡿⣼⢶⣆⠀⠀⠀⠀⢀⢀⣠⠾⠃⠉
⠠⢼⠇⠠⡅⠀⠠⠀⠀⣀⢤⣫⢿⣰⠀⡀⣀⠀⢠⠀⢠⠠⠄⡄⢙⠻⢶⣤⣀⣼⡆⠙⠀⠃⠉⠉⠉⠉⢻⣵⣿⠿⣏⠤⡟⢫⣵⠟⠛⠛⣽⣟⣾⣻⢯⡗⠮⣨⣤⠴⣊⡴⡟⠁⠀⠀⠀
⠈⠘⣧⣀⠀⡀⠈⡜⣗⣿⡾⠟⠛⠉⠁⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣈⣉⣙⣇⠀⠀⠀⠀⠀⠀⠀⠀⣿⠁⣰⣯⣠⣶⣿⠋⠀⠀⠜⣷⢙⣜⣉⡶⠶⠛⣉⣵⣾⡝⠂⠃⠀⠀⠀⠀
⠀⠀⠀⠈⠲⢬⣻⡿⠋⡡⠐⠀⠂⢰⡦⠖⠲⠲⠓⠻⠚⠓⠊⡋⠉⠙⢟⣿⡿⠛⠙⠀⠀⠀⠀⠀⣀⣴⡿⠿⠶⣭⣍⣙⣻⣿⣶⣆⡦⢞⢲⣛⣫⣅⠤⢶⣛⢭⠟⡾⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢶⠾⣋⣜⢷⢣⠁⠄⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡿⢿⠀⠀⢂⣠⣴⠞⣣⣤⣤⣶⢟⡟⠉⠁⠀⠀⠀⠛⣿⣿⣿⢷⢾⣿⠿⣟⡿⣻⠻⣇⢌⠙⠾⣅⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⡆⡷⣞⡭⣒⠈⠰⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠁⠂⠀⠆⠋⢩⡏⠀⢹⡯⣽⣿⠉⣇⠀⡀⠀⠀⠀⠀⢻⣿⣿⣮⢣⢮⡙⢦⡜⣱⢛⡬⡳⢜⣁⠈⠙⢦⣀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⣷⢿⣱⢎⡥⢈⠁⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠰⠀⢰⡿⡇⡿⠀⠀⣿⡅⠁⠀⠀⠀⠀⠘⣿⣿⣿⣯⢖⡙⢦⢫⡕⣎⢳⡹⢌⠦⠀⠀⠀⠸⣄⠀⠀⠀⠀
⠀⠀⠀⠀⣷⠠⣟⢺⡐⢀⠃⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡾⠱⡇⠁⠀⠀⠉⣧⡀⠈⠀⠀⠀⠀⢸⣿⣿⣿⣾⢡⡏⡖⣩⠎⣧⡙⡌⠒⠀⠀⠀⠀⣧⠀⠀⠀⠀
⠀⠀⠀⠀⢻⣐⣯⡳⢌⠄⠂⠈⢰⢀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡾⠁⠀⠁⠀⠀⠀⠀⠈⣇⠀⠀⠀⠀⠀⠀⠙⢿⢿⠣⠃⠆⠉⠄⠉⠀⠁⠀⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠸⣇⣾⡻⣼⠰⢀⠁⠂⣏⠶⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡞⠁⠀⠀⠀⠀⠀⠀⠀⠀⠘⣆⠈⠁⣀⡂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣯⡀⠀⠀⠀
⠀⠀⠀⠀⠀⣧⣹⣻⣜⣣⢦⢩⡔⣎⡷⢭⣫⢄⡄⠀⠀⠀⠀⠀⠀⠀⢠⡞⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣄⠀⠀⢠⢭⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀⠀
⠀⠀⠀⠀⠀⢽⠈⣷⣞⡵⣏⣾⢺⣖⣯⢷⣻⣞⣦⢧⣀⠀⡄⠀⠀⣴⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣆⠀⢏⢒⡶⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡿⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢸⣏⢿⣯⣿⣽⣾⣿⣯⣿⣿⣿⣿⣞⣿⢺⢧⠧⢄⡾⠹⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢷⣀⢾⡭⣛⡤⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢘⣏⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢾⡳⢹⣴⡏⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠳⣈⢹⣯⣗⡳⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⢺⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⢃⡴⠻⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢧⣰⡻⣳⢿⣢⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⣸⣿⣿⣿⣿⣿⣿⣿⣿⠟⣁⡴⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠑⢆⡹⢾⡗⣟⣒⡀⠀⠀⠀⠀⠀⠀⠀⣼⠛⠃⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢹⠏⣿⣿⣿⣿⣿⠿⢋⣠⠞⠩⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣌⠛⣼⢮⠼⠀⠀⠀⠀⠀⠀⢀⡟⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠘⡇⣿⡿⠟⢋⣴⠾⠋⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠣⡄⠑⡜⠀⠂⠆⠀⠀⠀⢸⣏⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢿⣤⠴⠊⠁⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⣌⠀⠄⠀⢢⠀⢀⡿⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⣄⠀⢘⠂⣼⡇⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢳⡀⢀⣿⠃⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠁⠉⠙⠀⠀⠀⠀⠀⠀⠀
        """
    ]
    print(random.choice(banners))

def spinner_animation(stop_event):
    spinner = itertools.cycle(['|', '/', '-', '\\'])
    while not stop_event.is_set():
        sys.stdout.write(f"\r\033[95mLoading {next(spinner)}\033[0m")
        sys.stdout.flush()
        time.sleep(0)

def loading_bar():
    bar_length = 30
    for i in range(bar_length + 1):
        percent = int(100 * (i / bar_length))
        bar = "█" * i + "-" * (bar_length - i)
        sys.stdout.write(f"\r\033[95mProgress: |{bar}| {percent}%\033[0m")
        sys.stdout.flush()
        time.sleep(0)
    print("""\n\033[95m
╔════════════════════════════════════╗
║░█░█░▀█▀░░░▀█▀░█░█░▀█▀░█▀█░░░░░░░▀▀█║
║░█▀█░░█░░░░░█░░█▄█░░█░░█░█░░░░▀░░░▀▄║
║░▀░▀░▀▀▀░░░░▀░░▀░▀░▀▀▀░▀░▀░░░░▀░░▀▀░║
╚════════════════════════════════════╝
\033[0m\n""")

def loading_screen():
    ascii_banner()
    stop_event = threading.Event()
    spinner_thread = threading.Thread(target=spinner_animation, args=(stop_event,))
    spinner_thread.start()
    loading_bar()
    stop_event.set()
    spinner_thread.join()

loading_screen()
bot.run(token, bot=False)