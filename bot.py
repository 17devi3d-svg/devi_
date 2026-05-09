import discord
from discord.ext import commands
from bot_logic import gen_pass
from settings import settings
def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>"
    password = ""

    for i in range(pass_length):
        password += random.choice(elements)

    return password
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

def gen_cartoon_quote(kartun):
    data_quote = {
        "spongebob": [
            {"character": "Spongebob", 
             "quote": "Aku siap! aku siap!"},
            {"character": "Patrick Star",
              "quote": "Pemujaan yang berlebihan itu tidak sehat."},
            {"character": "Squidward", 
             "quote": "Berhenti bersikap seperti anak kecil."},
            {"character": "Mr. Krab",
              "quote": "Uang lebih manis daripada madu!"}
        
    }

bot.run(setting['token'])