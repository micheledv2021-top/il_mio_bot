import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Hai fatto l\'accesso come {bot.user}')

@bot.command()
async def consigli(ctx):
    await ctx.send('i consigli che ti do per non inquinare sono: 1. non buttare cartacce a terra, 2. non usare troppa energia, 3. non usare acqua inutilmente ')



@bot.command()
async def busta(ctx):
    await ctx.send("busta va in plastica")

@bot.command()
async def cartone(ctx):
    await ctx.send("bidone della carta")

@bot.command()
async def tipidibidoni(ctx):
    await ctx.send("plastica giallo, carta blu, organico marrone, differienziata verde, metalli e alluminio giallo chiaro ")

@bot.command()
async def chenepensidellinquinamento(ctx):
    await ctx.send("L'inquinamento è unanimemente riconosciuto come una delle sfide globali più urgenti e gravi del nostro tempo. Si tratta di un problema complesso con ramificazioni profonde sull'ambiente, sulla salute umana e sull'economia mondiale")

@bot.command()
async def curiosità(ctx):
    await ctx.send("Sapevi che probabilmente abbiamo tutti delle microplastiche nel sangue, nei polmoni e persino nella placenta dei neonati? Non è più 'là fuori', è letteralmente parte di noi")

@bot.command()
async def ricordi(ctx):
    await ctx.send("Ricorda che domani devi fare lo zaino per domani")

@bot.command()
async def arrivederci(ctx):
    await ctx.send("ciao alla prossima!")


bot.run("MTQzNDkzMTQxOTU5OTMzOTcwMg.GUpD8q.eji62G4cj45lUknY2EfhstgLj9LqHObJmEMZiA")