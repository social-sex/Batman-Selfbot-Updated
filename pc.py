import os
import sys
import time
import subprocess
import random
import pyperclip
import ctypes
import pyautogui
from discord.ext import commands

class PCUtilityCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='shutdown')
    async def shutdown_pc(self, ctx):
        """Shuts down the PC."""
        try:
            await ctx.send("```Goodnight commander!, now shutting down the system..```")
            os.system("shutdown /s /t 1")
        except Exception as e:
            await ctx.send(f"An error occurred while trying to shut down the PC: {str(e)}")

    @commands.command(name='sleep')
    async def sleep_pc(self, ctx):
        """Puts the PC to sleep."""
        try:
            await ctx.send("```Putting the PC to sleep...```")
            ctypes.windll.user32.SetThreadExecutionState(0x8000)  # ES_CONTINUOUS
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        except Exception as e:
            await ctx.send(f"An error occurred while trying to put the PC to sleep: {str(e)}")

    @commands.command(name='hibernate')
    async def hibernate_pc(self, ctx):
        """Hibernates the PC."""
        try:
            await ctx.send("```Hibernating the PC...```")
            os.system("shutdown /h")
        except Exception as e:
            await ctx.send(f"An error occurred while trying to hibernate the PC: {str(e)}")

    @commands.command(name='pcthemelight')
    async def pcthemelight(self, ctx):
        """Changes Windows theme to light."""
        try:
            subprocess.run(['powershell', '-Command', 'Set-ItemProperty -Path "HKCU:\\Software\\Microsoft\\Windows\\CurrentVersion\\Themes" -Name "Personalize" -Value 1'], check=True)
            await ctx.send("Windows theme changed to light.")
        except subprocess.CalledProcessError as e:
            await ctx.send(f"An error occurred while changing the theme: {e}")
        except Exception as e:
            await ctx.send(f"An unexpected error occurred: {e}")

    @commands.command(name='pcthemedark')
    async def pcthemedark(self, ctx):
        """Changes Windows theme to dark."""
        try:
            subprocess.run(['powershell', '-Command', 'Set-ItemProperty -Path "HKCU:\\Software\\Microsoft\\Windows\\CurrentVersion\\Themes" -Name "Personalize" -Value 0'], check=True)
            await ctx.send("Windows theme changed to dark.")
        except subprocess.CalledProcessError as e:
            await ctx.send(f"An error occurred while changing the theme: {e}")
        except Exception as e:
            await ctx.send(f"An unexpected error occurred: {e}")

    @commands.command(name='pc_color_red')
    async def pc_color_red(self, ctx):
        """Changes Windows color to red."""
        try:
            subprocess.run(['powershell', '-Command', 'Set-ItemProperty -Path "HKCU:\\Control Panel\\Colors" -Name "Window" -Value "255 0 0"'], check=True)
            await ctx.send("Windows color changed to red.")
        except subprocess.CalledProcessError as e:
            await ctx.send(f"An error occurred while changing the color: {e}")
        except Exception as e:
            await ctx.send(f"An unexpected error occurred: {e}")

    @commands.command(name='pc_color_blue')
    async def pc_color_blue(self, ctx):
        """Changes Windows color to blue."""
        try:
            subprocess.run(['powershell', '-Command', 'Set-ItemProperty -Path "HKCU:\\Control Panel\\Colors" -Name "Window" -Value "0 0 255"'], check=True)
            await ctx.send("Windows color changed to blue.")
        except subprocess.CalledProcessError as e:
            await ctx.send(f"An error occurred while changing the color: {e}")
        except Exception as e:
            await ctx.send(f"An unexpected error occurred: {e}")

    @commands.command()
    async def taskmngr(self, ctx):
        """Open Windows Task Manager."""
        try:
            subprocess.Popen("taskmgr")
            await ctx.send("Opening Windows Task Manager...")
        except Exception as e:
            await ctx.send(f"An error occurred while trying to open Task Manager: {str(e)}")

    @commands.command()
    async def controlpanel(self, ctx):
        """Open Windows Control Panel."""
        try:
            subprocess.Popen("control")
            await ctx.send("Opening Windows Control Panel...")
        except Exception as e:
            await ctx.send(f"An error occurred while trying to open Control Panel: {str(e)}")
           
def setup(bot):
   bot.add_cog(PCUtilityCog(bot))
