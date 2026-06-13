import discord
from discord import app_commands
from discord.ext import commands

# 🎨 fonte estilizada (tem que repetir ou importar de utils depois)
normal = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
estilizado = "𝑎𝑏𝑐𝑑𝑒𝑓𝑔ℎ𝒾𝒿𝓀𝓁𝓂𝓃𝑜𝓅𝓆𝓇𝓈𝓉𝓊𝓋𝓌𝓍𝓎𝓏𝒜𝐵𝒞𝒟𝐸𝐹𝒢𝐻𝐼𝒥𝒦𝐿𝑀𝑁𝑂𝑃𝑄𝑅𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵"

def converter(texto: str):
    resultado = ""
    for c in texto:
        if c in normal:
            resultado += estilizado[normal.index(c)]
        else:
            resultado += c
    return resultado


class Canal(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="canal", description="Cria um canal dentro de uma categoria (ID)")
    @app_commands.describe(
        categoria="ID da categoria",
        emoji="Emoji do canal",
        nome="Nome do canal"
    )
    async def canal(self, interaction: discord.Interaction, categoria: str, emoji: str, nome: str):

        guild = interaction.guild

        category = guild.get_channel(int(categoria))

        if not isinstance(category, discord.CategoryChannel):
            await interaction.response.send_message(
                "❌ Categoria inválida.",
                ephemeral=True
            )
            return

        nome_formatado = converter(nome)
        canal_nome = f"《{emoji}》{nome_formatado}"

        channel = await guild.create_text_channel(
            name=canal_nome,
            category=category
        )

        await interaction.response.send_message(
            f"✅ Canal criado: {channel.mention}",
            ephemeral=True
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(Canal(bot))