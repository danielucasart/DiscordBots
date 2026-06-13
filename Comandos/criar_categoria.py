import discord
from discord import app_commands
from discord.ext import commands


class CriarCategoria(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="criar_categoria", description="Cria uma categoria no servidor")
    @app_commands.describe(nome="Nome da categoria")
    async def criar_categoria(self, interaction: discord.Interaction, nome: str):

        category = await interaction.guild.create_category(name=nome)

        await interaction.response.send_message(
            f"✅ Categoria criada: **{category.name}**\nID: `{category.id}`",
            ephemeral=True
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(CriarCategoria(bot))