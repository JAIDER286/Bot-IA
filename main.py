import discord
from discord.ext import commands
import os, random
from modelo import *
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

@bot.command()
async def ver_me(ctx):
    if ctx.message.attachments:
        for archivo in ctx.message.attachments:
            file_name = archivo.filename
            file_url = archivo.url
            await archivo.save(f"./img/{file_name}")
            await ctx.send(f"Su imagen se almaceno en la ruta: ./img/{file_url} ")
            class_name, confidense_score = get_class(f"./img/{file_name}")
            respuesta = f"**Prediccion:** {class_name} \n **Certeza:**{confidense_score}"
            await ctx.send(respuesta)
    else:
        await ctx.send("No se ingresó ninguna imagen :o )")                    


bot.run("MTMzNTI0MTYyMDc2MDU2Mzc5Mg.GFb3ot.AYcwt5WK9WEpjzknwjvESqe0MI3Y0oWD93AiRg")