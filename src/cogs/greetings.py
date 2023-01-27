# src/cogs/greetings.py
from discord.ext import commands

# Cada classe de Cog é um módulo que agrupa comandos, eventos, etc.
class Greetings(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # O decorador @commands.command() transforma a função em um comando de bot
    @commands.command(
        name='hello',
        help='Envia um cumprimento amigável.',
        aliases=['oi', 'ola']
    )
    async def hello_command(self, ctx):
        """
        Comando que responde com uma saudação.
        """
        # ctx (context) contém todas as informações da mensagem (autor, canal, etc.)
        author_name = ctx.author.display_name
        await ctx.send(f'Olá, {author_name}! Estou funcionando perfeitamente.')

# Função setup, essencial para que o bot possa carregar este Cog
async def setup(bot):
    await bot.add_cog(Greetings(bot))