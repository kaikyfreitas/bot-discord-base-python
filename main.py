# main.py
import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
PREFIX = os.getenv('DISCORD_PREFIX')

# Define as 'intents' (intenções) do bot. Essencial para receber eventos.
intents = discord.Intents.default()
intents.message_content = True 

# Cria a instância do bot, definindo o prefixo e as intents
bot = commands.Bot(command_prefix=PREFIX, intents=intents)

# Evento que é acionado quando o bot está pronto e conectado
@bot.event
async def on_ready():
    print(f'------------------------------------------------')
    print(f'✅ Bot conectado como {bot.user}')
    print(f'------------------------------------------------')
    await load_cogs()

# Função para carregar todos os Cogs da pasta 'cogs'
async def load_cogs():
    print("--- Carregando Cogs ---")
    for filename in os.listdir('./src/cogs'):
        # Carrega apenas arquivos .py e ignora arquivos de sistema
        if filename.endswith('.py') and not filename.startswith('__'):
            try:
                # O nome do cog é o caminho do arquivo, com '.' em vez de '/'
                cog_name = f'src.cogs.{filename[:-3]}'
                await bot.load_extension(cog_name)
                print(f'[+] Cog carregado: {filename}')
            except Exception as e:
                print(f'[!] Falha ao carregar o cog {filename}: {e}')
    print("-------------------------")

# Inicia o bot com o token
bot.run(TOKEN)