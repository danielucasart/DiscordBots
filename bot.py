import discord
from discord.ext import commands
import asyncio
import os


class MeuBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.guilds = True

        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        # 🔁 carregar todos os comandos da pasta Comandos
        for filename in os.listdir("./Comandos"):
            if filename.endswith(".py"):
                await self.load_extension(f"Comandos.{filename[:-3]}")

        # 🔄 sincronizar slash commands
        await self.tree.sync()
        print("🔄 Slash commands sincronizados")

    async def on_ready(self):
        print(f"🤖 Bot online como {self.user}")


bot = MeuBot()

bot.run(os.getenv("TOKEN"))