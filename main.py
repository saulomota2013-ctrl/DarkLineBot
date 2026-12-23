import os
import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")

class DarkLineBot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = DarkLineBot()

@bot.event
async def on_ready():
    print(f"{bot.user} está online!")

@bot.tree.command(name="ajuda", description="Mostra os comandos do DarkLine Bot")
async def ajuda(interaction: discord.Interaction):
    await interaction.response.send_message(
        "🌑 **DarkLine Bot**\nComandos disponíveis: /ajuda"
    )

if TOKEN:
    bot.run(TOKEN)
else:
    print("Token não configurado!")
